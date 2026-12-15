"""Turn every dataset of the expansion registry into one prepared file that the ``expansion`` source reads.

For each dataset this writes ``<out>/<name>.parquet`` (inputs, target, helper columns) and ``<out>/<name>.json``
(task kind, target, categorical inputs, groups, time order, sources and checksums), and it records every
prepared file in expansion/prepared.csv with its SHA-256, so that a run elsewhere can check it has the same data.

The rules (amendment 5 in expansion/rules.yaml, committed before any model is run on a new dataset):

* inputs are what the source publishes, minus identifiers, the source's other designated targets and columns
  that are computed from the target (each drop is listed below with its reason);
* categorical inputs stay text here; the source turns them into "x is c" attributes (top 10 levels + other);
* binary targets: 1 = the less frequent class; anomaly targets: 1 = anomaly; multi-label: labels with at least
  20 positive rows;
* rows capped at 50,000: the last rows of a time series (an equal number from each series of a multi-series
  set), whole groups in seeded order for grouped data with at least 20 groups, a stratified sample otherwise;
* grouped data (patients, subjects, instances): groups in seeded random order, so that the hold-out (the last
  15 % of groups) and the grouped folds are random sets of whole groups;
* after preparation the eligibility checks are run again on what is kept (500 unique rows, 20 rows in the
  smallest class, 20 anomalies or anomaly events in the hold-out); a dataset that now fails is reported and
  replaced by the registry's rules.

Usage: python scripts/expansion_prepare.py [--only NAME,...] [--pool development|confirmation|all] [--cache DIR]
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import os
import re
import sys
import urllib.request
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
SEED = 712279371  # expansion/rules.yaml
CAP = 50_000
HOLDOUT = 0.15
TOP_LEVELS = 10

_spec = importlib.util.spec_from_file_location("expansion_check", ROOT / "scripts" / "expansion_check.py")
chk = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(chk)

KIND = {
    "regression": "regression",
    "binary_classification": "binary",
    "multiclass_classification": "multiclass",
    "anomaly_detection": "anomaly",
    "multilabel_classification": "multilabel",
}

# Columns dropped per dataset, with the reason. Decided from the sources' documentation, before any model run.
DROP = {
    "Steel Industry Energy Consumption": {
        "CO2(tCO2)": "computed from the energy used (the target) with a fixed emission factor",
        "Load_Type": "the source's own designated target",
    },
    "Seoul Bike Sharing Demand": {"Functioning Day": "the source's own designated target"},
    "SUPPORT2": {
        "id": "identifier",
        "death": "outcome (a designated target)",
        "hospdead": "outcome (a designated target)",
        "sfdm2": "outcome (a designated target)",
        "d.time": "follow-up time, known only after the stay",
        "charges": "hospital charges of the whole stay, which grow with its length (the target)",
        "totcst": "total cost of the whole stay, which grows with its length (the target)",
        "totmcst": "total micro-cost of the whole stay, which grows with its length (the target)",
    },
    "Cervical Cancer (Risk Factors)": {
        "Hinselmann": "another diagnostic test, a designated target of the source",
        "Schiller": "another diagnostic test, a designated target of the source",
        "Citology": "another diagnostic test, a designated target of the source",
    },
    "Mammographic Mass": {"BI-RADS": "the source marks it non-predictive (the radiologist's assessment)"},
    "Glioma Grading Clinical and Mutation Features": {"Case_ID": "identifier", "Project": "source cohort label"},
    "Ozone Level Detection": {"Dataset": "selects the eight-hour or the one-hour version"},
}
MISSING = {"Air Quality": [-200], "Cervical Cancer (Risk Factors)": ["?"], "Mammographic Mass": ["?"]}


def sha256(path: Path) -> str:
    return chk.sha256(path)


def slug(name: str) -> str:
    s = re.sub(r"[^0-9a-zA-Z]+", "_", name).strip("_").lower()
    return re.sub(r"_+", "_", s)


def clean_name(c: str) -> str:
    """Column names without the words the formula text uses ("is", "about", "above") and without spaces."""
    c = " ".join(str(c).split())
    return c.replace(" ", "_")


def _get_json(url: str, dest: Path):
    if not dest.exists():
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(chk._retry(lambda: urllib.request.urlopen(url, timeout=120).read()))
    return json.loads(dest.read_text())


def _is_text(s: pd.Series) -> bool:
    return s.dtype == object or str(s.dtype) in ("category", "bool", "string", "str", "boolean")


# ----------------------------------------------------------------------------- per source: raw table + spec
def load_beyondarena(r: dict, cache: Path):
    path = r["source_ref"].split(":", 1)[1]
    folder = path.rsplit("/", 1)[0]
    raw = chk.fetch(chk.BA_FILE + path, cache / "beyondarena" / f"{r['name']}.parquet")
    dtypes = _get_json(chk.BA_FILE + folder + "/dtypes.json", cache / "beyondarena" / f"{r['name']}.dtypes.json")
    task = _get_json(
        chk.BA_FILE + folder + "/task_metadata.predictive-ml-task-mold-v1.json",
        cache / "beyondarena" / f"{r['name']}.task.json",
    )
    df = pd.read_parquet(raw)
    target = task["target_column_name"]
    group, time = task.get("group_on"), task.get("time_on")
    skip = {target, group, time}
    cats = [
        c
        for c in df.columns
        if c not in skip and (dtypes.get(c) in ("category", "object", "string", "bool") or _is_text(df[c]))
    ]
    return df, dict(target=target, categorical=cats, group=group, time=time, raw=raw)


def load_grinsztajn(r: dict, cache: Path):
    path = r["source_ref"].split(":", 1)[1]
    raw = chk.fetch(chk.GR_FILE + path, cache / "grinsztajn" / f"{path.split('/')[0]}__{r['name']}.csv")
    df = pd.read_csv(raw)
    cats = [c for c in df.columns[:-1] if _is_text(df[c])]
    return df, dict(
        target=df.columns[-1],
        categorical=cats,
        raw=raw,
        note="categories are published as integer codes without type information and are used as numbers",
    )


def _uci(r: dict, cache: Path):
    uid = int(r["source_ref"].split(":")[1])
    meta = _get_json(f"https://archive.ics.uci.edu/api/dataset?id={uid}", cache / "uci" / f"{uid}.meta.json")["data"]
    raw = chk.fetch(meta["data_url"], cache / "uci" / f"{uid}.csv")
    na = MISSING.get(r["name"], [])
    df = pd.read_csv(raw, low_memory=False, na_values=[str(v) for v in na] + ["?"])
    for v in na:
        if not isinstance(v, str):
            df = df.replace(v, np.nan)
    return uid, meta, df, raw


def load_uci(r: dict, cache: Path):
    uid, meta, df, raw = _uci(r, cache)
    var = pd.DataFrame(meta["variables"])
    types = dict(zip(var["name"], var["type"], strict=False))
    roles = dict(zip(var["name"], var["role"], strict=False))
    target = r["target"]
    name = r["name"]
    drops = dict(DROP.get(name, {}))
    for c in df.columns:
        if roles.get(c) == "ID" and c not in drops and types.get(c) != "Date":
            drops[c] = "identifier"
    time = None
    if name == "Ozone Level Detection":
        df = df[df["Dataset"].astype(str) == "8hr"].copy()
        df["__time"] = pd.to_datetime(df["Date"], errors="coerce")
        drops["Date"] = "date (rows are kept in its order)"
        target = "Class" if "Class" in df.columns else target
        time = "__time"
    elif name in ("Air Quality", "Individual Household Electric Power Consumption"):
        df["__time"] = pd.to_datetime(
            df["Date"].astype(str) + " " + df["Time"].astype(str), errors="coerce", dayfirst=name != "Air Quality"
        )
        drops.update({"Date": "date (rows are kept in its order)", "Time": "time of day (given as calendar inputs)"})
        time = "__time"
    elif name == "Seoul Bike Sharing Demand":
        df["__time"] = pd.to_datetime(df["Date"], dayfirst=True, errors="coerce") + pd.to_timedelta(df["Hour"], "h")
        drops["Date"] = "date (rows are kept in its order)"
        time = "__time"
    elif name == "Metro Interstate Traffic Volume":
        df["__time"] = pd.to_datetime(df["date_time"], errors="coerce")
        df = df.drop_duplicates("__time", keep="first")  # one row per hour (the source repeats hours per weather)
        drops["date_time"] = "date and time (rows are kept in its order)"
        time = "__time"
    elif name == "Steel Industry Energy Consumption":
        df["__time"] = pd.to_datetime(df["date"], dayfirst=True, errors="coerce")
        drops["date"] = "date and time (rows are kept in its order)"
        time = "__time"
    elif name == "EEG Eye State":
        df["__time"] = np.arange(len(df), dtype=float)  # samples in recording order
        time = "__time"
    other_targets = [c for c in (meta.get("target_col") or []) if c != target and c in df.columns]
    for c in other_targets:
        drops.setdefault(c, "the source's other designated target")
    df = df.drop(columns=[c for c in drops if c in df.columns])
    cats = []
    for c in df.columns:
        if c in (target, "__time"):
            continue
        if _is_text(df[c]) or (types.get(c) == "Categorical" and df[c].nunique() <= 20):
            cats.append(c)
    return df, dict(
        target=target,
        categorical=cats,
        time=time,
        raw=raw,
        drops=drops,
        url=f"https://archive.ics.uci.edu/dataset/{uid}",
    )


def load_adbench(r: dict, cache: Path):
    path = chk.adbench_file(cache, r["name"])
    d = np.load(path, allow_pickle=True)
    X = np.asarray(d["X"], dtype=float)
    df = pd.DataFrame(X, columns=[f"x{i + 1}" for i in range(X.shape[1])])
    df["y"] = np.asarray(d["y"]).astype(int)
    return df, dict(
        target="y", categorical=[], raw=path, note="ADBench publishes the inputs without names (x1, x2, ...)"
    )


def load_mtsbench(r: dict, cache: Path):
    """One series = its train, val and test files in that order (mTSBench cuts each series in time; some files
    number their rows from 1 again, so the files are joined in order and not sorted by their timestamps)."""
    name = r["name"]
    tree = chk.get_json(chk.MT_TREE + name + "?recursive=true")
    files = sorted(x["path"] for x in tree if x["type"] == "file" and x["path"].endswith(".csv"))
    series: dict[str, list[str]] = {}
    for f in files:
        m = re.match(r"(.*)_(train|val|test)\.csv$", f)
        series.setdefault(m.group(1) if m else f[:-4], []).append(f)
    order = {"train": 0, "val": 1, "test": 2}
    parts = []
    for k, fs in series.items():
        fs = sorted(fs, key=lambda f: order.get(re.sub(r".*_(train|val|test)\.csv$", r"\1", f), 3))
        d = pd.concat([pd.read_csv(chk.fetch(chk.MT_FILE + f, cache / "mtsbench" / f)) for f in fs], ignore_index=True)
        if "timestamp" in d.columns:  # files are kept in their order: some restart their timestamps at 1
            d = d.drop(columns=["timestamp"])
        d.columns = [str(c).strip() for c in d.columns]
        lab = [c for c in d.columns if c.lower() in ("is_anomaly", "label", "anomaly")][0]
        d = d.rename(columns={lab: "is_anomaly"})
        d["__entity"] = k.rsplit("/", 1)[-1]
        d["__pos"] = np.arange(len(d)) / max(len(d) - 1, 1)
        parts.append(d)
    df = pd.concat(parts, ignore_index=True)
    return df, dict(target="is_anomaly", categorical=[], entity="__entity", raw=None, multi_series=len(series))


def load_mlc(r: dict, cache: Path):
    if r["source"] == "UCI":
        uid, meta, df, raw = _uci(r, cache)
        labs = [c for c in meta["target_col"] if c in df.columns and df[c].nunique() <= 2]
        ids = [v["name"] for v in meta["variables"] if v["role"] == "ID" and v["name"] in df.columns]
        drop = [c for c in meta["target_col"] if c not in labs and c in df.columns] + ids
        df = df.drop(columns=drop)
        for c in labs:
            df[c] = (pd.to_numeric(df[c], errors="coerce") > 0).astype(float)
        url = f"https://archive.ics.uci.edu/dataset/{uid}"
    else:
        raw = chk.fetch(chk.ML_FILE + f"{r['name']}.csv", cache / "mlc" / f"{r['name']}.csv")
        df = pd.read_csv(raw)
        labs = [c for c in df.columns if c.endswith("__target")]
        df = df.rename(columns={c: c[: -len("__target")] for c in labs})
        labs = [c[: -len("__target")] for c in labs]
        url = "https://huggingface.co/datasets/imodels/multitask-tabular-datasets"
    keep = [c for c in labs if df[c].sum() >= 20]
    df = df.drop(columns=[c for c in labs if c not in keep])
    cats = [c for c in df.columns if c not in keep and _is_text(df[c])]
    return df, dict(target=None, labels=keep, categorical=cats, raw=raw, url=url)


# ----------------------------------------------------------------------------- common steps
def binary_target(s: pd.Series) -> tuple[pd.Series, str]:
    vc = s.astype(str).value_counts()
    pos = sorted(vc.index, key=lambda v: (vc[v], v))[0]  # the less frequent class (ties: the first by name)
    return (s.astype(str) == pos).astype(float).where(s.notna()), pos


def cap_rows(df: pd.DataFrame, info: dict, kind: str, rng: np.random.Generator) -> tuple[pd.DataFrame, str]:
    n = len(df)
    if n <= CAP:
        return df, "all rows"
    if info.get("entity"):  # several series: an equal number of last rows from each
        k = info["multi_series"]
        per = int(np.ceil(CAP / k))
        from_end = df.groupby("__entity", sort=False).cumcount(ascending=False)
        out = df[from_end.to_numpy() < per].copy()
        i = out.groupby("__entity", sort=False).cumcount()
        size = out.groupby("__entity", sort=False)["__entity"].transform("size")
        out["__pos"] = i / (size - 1).clip(lower=1)
        return out.reset_index(drop=True), f"the last {per:,} rows of each of {k} series"
    if info.get("group") and df["__group"].nunique() >= 20:
        groups = df["__group"].drop_duplicates().to_numpy()
        order = rng.permutation(len(groups))
        sizes = df.groupby("__group", sort=False).size()
        keep, total = [], 0
        for i in order:
            g = groups[i]
            if total + sizes[g] > CAP and keep:
                break
            keep.append(g)
            total += sizes[g]
        return df[df["__group"].isin(keep)], f"{len(keep):,} whole groups in seeded order ({total:,} rows)"
    if info.get("time"):
        return df.iloc[-CAP:], f"the last {CAP:,} rows in time order"
    from sklearn.model_selection import train_test_split

    strat = df["__y"] if kind in ("binary", "multiclass", "anomaly") else None
    keep, _ = train_test_split(np.arange(n), train_size=CAP, random_state=SEED % (2**32), stratify=strat)
    return df.iloc[np.sort(keep)], f"a {'stratified ' if strat is not None else ''}sample of {CAP:,} rows"


def holdout_events(df: pd.DataFrame, info: dict) -> int:
    """Anomaly events (runs of anomalous rows) in the last 15 % of each series."""
    total = 0
    for _, g in df.groupby("__entity", sort=False) if info.get("entity") else [(None, df)]:
        y = g["__y"].to_numpy()
        tail = y[int(len(y) * (1 - HOLDOUT)) :]
        total += int(((tail[1:] == 1) & (tail[:-1] == 0)).sum() + (tail[:1] == 1).sum())
    return total


def prepare_one(r: dict, cache: Path, out: Path) -> dict:
    src = r["source"]
    loader = {
        "BeyondArena": load_beyondarena,
        "Grinsztajn et al.": load_grinsztajn,
        "UCI": load_uci,
        "ADBench": load_adbench,
        "mTSBench": load_mtsbench,
        "MLC port": load_mlc,
    }.get(src)
    if r["stratum"] == "multilabel" or r["problem"] == "multilabel_classification":
        loader = load_mlc
    df, info = loader(r, cache)
    kind = KIND[r["problem"]]
    name = slug(r["name"])
    rows_raw = len(df)
    notes = [info["note"]] if info.get("note") else []
    # helper columns
    if info.get("group"):
        df["__group"] = df[info["group"]].astype(str)
        df = df.drop(columns=[info["group"]])
    if info.get("time") and info["time"] != "__time":
        df["__time"] = df[info["time"]]
        df = df.drop(columns=[info["time"]])
    target = info.get("target")
    labels = info.get("labels") or []
    if kind == "multilabel":
        df = df.dropna(subset=labels)
    else:
        df = df[df[target].notna()].copy()
        if kind == "binary":
            df["__y"], pos = binary_target(df[target])
            notes.append(f"1 = {target} is {pos!r} (the less frequent class)")
        elif kind == "anomaly":
            df["__y"] = (pd.to_numeric(df[target], errors="coerce") > 0).astype(float)
        elif kind == "multiclass":
            df["__y"] = df[target].astype(str)
        else:
            df["__y"] = pd.to_numeric(df[target], errors="coerce")
            df = df[df["__y"].notna()]
        df = df.drop(columns=[target])
    # order: time, series position, or groups in seeded random order
    rng = np.random.default_rng(SEED)
    time_series = bool(info.get("time") or info.get("entity")) or r["stratum"] in ("ts_events", "ts_anomaly")
    if info.get("time"):
        df = df.iloc[
            np.argsort(
                pd.to_datetime(df["__time"], errors="coerce").to_numpy()
                if not np.issubdtype(df["__time"].dtype, np.number)
                else df["__time"].to_numpy(),
                kind="stable",
            )
        ]
    if info.get("group"):
        groups = df["__group"].drop_duplicates().to_numpy()
        rank = dict(zip(groups[rng.permutation(len(groups))], range(len(groups)), strict=True))
        key = df["__group"].map(rank).to_numpy()
        df = df.iloc[np.argsort(key, kind="stable")]  # within a group the rows keep their (time) order
    df = df.reset_index(drop=True)
    df, cap = cap_rows(df, info, kind, np.random.default_rng(SEED))
    if info.get("entity"):  # rows in order of their relative position, so the last 15 % is every series' end
        df = df.iloc[np.lexsort((df["__entity"].to_numpy(), df["__pos"].to_numpy()))].reset_index(drop=True)
    # inputs
    helpers = {"__y", "__group", "__time", "__entity", "__pos"} | set(labels)
    inputs = [c for c in df.columns if c not in helpers]
    cats = [c for c in info.get("categorical", []) if c in inputs]
    for c in inputs:
        if c not in cats:
            df[c] = pd.to_numeric(df[c], errors="coerce")
    const = [c for c in inputs if df[c].nunique(dropna=True) <= 1]
    df = df.drop(columns=const)
    inputs = [c for c in inputs if c not in const]
    cats = [c for c in cats if c in inputs]
    rename = {c: clean_name(c) for c in inputs}
    if len(set(rename.values())) != len(rename):
        raise ValueError(f"{name}: column names collide after cleaning")
    df = df.rename(columns=rename)
    inputs, cats = [rename[c] for c in inputs], [rename[c] for c in cats]
    for c in cats:
        df[c] = df[c].astype("string")
    # checks again, on what is kept
    fails = []
    uniq = len(df[inputs + (["__y"] if "__y" in df else labels)].drop_duplicates())
    if r["stratum"] != "ts_anomaly" and uniq < 500:
        fails.append(f"{uniq} unique rows (under 500)")
    if kind in ("binary", "multiclass"):
        vc = df["__y"].value_counts()
        if vc.min() < 20:
            fails.append(f"smallest class {int(vc.min())} rows (under 20)")
    if kind == "anomaly":
        if time_series and r["stratum"] == "ts_anomaly":
            ev = holdout_events(df, info)
            if ev < 20:
                fails.append(f"{ev} anomaly events in the hold-out (under 20)")
        elif df["__y"].sum() * HOLDOUT < 20:
            fails.append(f"{int(df['__y'].sum())} anomalies: under 20 expected in the hold-out")
    if kind == "multilabel" and len(labels) < 2:
        fails.append("fewer than 2 labels with 20 positive rows")
    n_enc = (len(inputs) - len(cats)) + sum(
        min(df[c].nunique(), TOP_LEVELS) + (df[c].nunique() > TOP_LEVELS) for c in cats
    )
    if n_enc > 300:
        fails.append(f"{n_enc} inputs after encoding (over 300)")
    meta = dict(
        name=name,
        title=r["name"],
        pool=r["pool"],
        stratum=r["stratum"],
        domain=r["domain"],
        source=src,
        source_ref=r["source_ref"],
        licence=r.get("licence"),
        url=info.get("url") or r["source_ref"],
        kind=kind,
        target=target,
        labels=labels,
        inputs=inputs,
        categorical=cats,
        grouped=bool(info.get("group")),
        group_on=info.get("group"),
        time_series=time_series,
        time_features=r["stratum"] in ("ts_events", "ts_anomaly"),
        entities=bool(info.get("entity")),
        rows_raw=rows_raw,
        rows=len(df),
        rows_unique=uniq,
        cap=cap,
        dropped={rename.get(k, k): v for k, v in (info.get("drops") or {}).items()},
        constant_dropped=const,
        notes=notes,
        source_sha256=sha256(Path(info["raw"])) if info.get("raw") else None,
        fails="; ".join(fails),
    )
    path = out / f"{name}.parquet"
    df.to_parquet(path, index=False)
    meta["sha256"] = sha256(path)
    (out / f"{name}.json").write_text(json.dumps(meta, indent=1, default=str))
    return meta


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", default=os.environ.get("IBALAB_CACHE", "/tmp/ibcache") + "/expansion")
    ap.add_argument("--pool", default="all")
    ap.add_argument("--only", default="")
    ap.add_argument("--skip-done", action="store_true", help="leave datasets that already have a prepared file")
    args = ap.parse_args()
    cache = Path(args.cache)
    out = cache / "prepared"
    out.mkdir(parents=True, exist_ok=True)
    reg = pd.read_csv(ROOT / "expansion" / "registry.csv")
    reg = reg[reg["status"] == "checked"]
    if args.pool != "all":
        reg = reg[reg["pool"] == args.pool]
    only = [x for x in args.only.split(",") if x]
    if only:
        reg = reg[reg["name"].map(slug).isin(only) | reg["name"].isin(only)]
    rows = []
    for r in reg.to_dict("records"):
        if r["source"] in ("MedMNIST v2",):
            continue  # images: scripts/expansion_images.py
        if args.skip_done and (out / f"{slug(r['name'])}.json").exists():
            m = json.loads((out / f"{slug(r['name'])}.json").read_text())
        else:
            try:
                m = prepare_one(r, cache, out)
            except Exception as e:  # report and go on
                print(f"FAILED {r['name']}: {type(e).__name__}: {e}", flush=True)
                continue
        rows.append(
            {
                k: m[k]
                for k in ("pool", "name", "title", "kind", "rows", "inputs", "categorical", "cap", "fails", "sha256")
            }
        )
        rows[-1]["inputs"], rows[-1]["categorical"] = len(m["inputs"]), len(m["categorical"])
        print(
            f"{m['pool']:12} {m['name']:45} {m['kind']:10} rows {m['rows']:>6} inputs {len(m['inputs']):>3} "
            f"(categorical {len(m['categorical'])})  {m['cap']}  {('FAILS: ' + m['fails']) if m['fails'] else ''}",
            flush=True,
        )
    if rows:
        p = ROOT / "expansion" / "prepared.csv"
        old = pd.read_csv(p) if p.exists() else pd.DataFrame()
        new = pd.DataFrame(rows)
        if not old.empty:
            old = old[~old["name"].isin(new["name"])]
        pd.concat([old, new]).sort_values(["pool", "name"]).to_csv(p, index=False)


if __name__ == "__main__":
    sys.exit(main())
