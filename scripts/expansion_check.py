"""Download every drawn dataset, run the full eligibility checks, and replace failures in seeded order.

Reads expansion/draw.csv and expansion/candidates.csv; writes expansion/registry.csv: one row per dataset of
the final pools, with its file address and SHA-256, size, the checks' results, and, for a replacement, the
family it replaced and why. A dataset whose host is not reachable from here is kept with status "pending"
(it is checked when downloaded; a failure then is replaced by the same rule).

Usage: python scripts/expansion_check.py [--cache DIR]
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
import time
import urllib.error
import urllib.request
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
BA_FILE = "https://huggingface.co/datasets/TabArena/BeyondArena/resolve/main/"
GR_FILE = "https://huggingface.co/datasets/inria-soda/tabular-benchmark/resolve/main/"
MT_TREE = "https://huggingface.co/api/datasets/PLAN-Lab/mTSBench/tree/main/"
MT_FILE = "https://huggingface.co/datasets/PLAN-Lab/mTSBench/resolve/main/"
ML_FILE = "https://huggingface.co/datasets/imodels/multitask-tabular-datasets/resolve/main/"
HOLDOUT = 0.15
CAP = 50_000


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def _retry(fn, tries: int = 8):
    for attempt in range(tries):
        try:
            return fn()
        except urllib.error.HTTPError as e:  # Hugging Face rate limits (429): wait and retry
            if e.code != 429 or attempt == tries - 1:
                raise
            time.sleep(15 * (attempt + 1))


def fetch(url: str, dest: Path) -> Path:
    if not (dest.exists() and dest.stat().st_size > 0):
        dest.parent.mkdir(parents=True, exist_ok=True)
        tmp = dest.with_suffix(dest.suffix + ".part")
        _retry(lambda: urllib.request.urlretrieve(url, tmp))
        tmp.rename(dest)
    return dest


def get_json(url: str):
    return _retry(lambda: json.load(urllib.request.urlopen(url, timeout=120)))


def tab_checks(df: pd.DataFrame, target, drop, problem: str) -> dict:
    targets = [target] if isinstance(target, str) else list(target)
    X = df.drop(columns=[c for c in targets + list(drop) if c in df.columns])
    cat = [c for c in X.columns if X[c].dtype == object or str(X[c].dtype) in ("category", "bool", "string", "str")]
    text = [c for c in cat if X[c].astype(str).str.len().median() > 30 and X[c].nunique() > 50]
    enc = (X.shape[1] - len(cat)) + sum(min(X[c].nunique(), 10) for c in cat if c not in text)
    out = dict(
        rows=len(df),
        rows_unique=len(df.drop_duplicates()),
        inputs=X.shape[1],
        categorical=len(cat),
        encoded_inputs=enc,
        text_cols=len(text),
    )
    fails = []
    if out["rows_unique"] < 500:
        fails.append("under 500 unique rows")
    if enc > 300:
        fails.append("over 300 encoded inputs")
    if text:
        fails.append("free-text columns")
    if "class" in problem or problem == "anomaly_detection":
        vc = df[targets[0]].value_counts()
        out.update(classes=len(vc), min_class=int(vc.min()))
        if problem == "anomaly_detection":
            if vc.min() * HOLDOUT < 20:
                fails.append("fewer than 20 anomalies expected in the hold-out")
        elif vc.min() < 20:
            fails.append("smallest class under 20")
    out["fails"] = "; ".join(fails)
    return out


def check_beyondarena(r: dict, cache: Path) -> tuple[dict, Path]:
    path = r["source_ref"].split(":", 1)[1]
    dest = fetch(BA_FILE + path, cache / "beyondarena" / f"{r['name']}.parquet")
    df = pd.read_parquet(dest)
    drop = [c for c in [r.get("group_on"), r.get("time_on")] if isinstance(c, str)]
    out = tab_checks(df, r["target"], drop, r["problem"])
    if r["stratum"] == "ts_events" and "class" in r["problem"]:
        vc = df[r["target"]].value_counts()
        out["fails"] = "" if vc.min() * HOLDOUT >= 20 else "fewer than 20 events expected in the hold-out"
    return out, dest


def check_grinsztajn(r: dict, cache: Path) -> tuple[dict, Path]:
    path = r["source_ref"].split(":", 1)[1]
    sub = path.split("/")[0]
    dest = fetch(GR_FILE + path, cache / "grinsztajn" / f"{sub}__{r['name']}.csv")
    df = pd.read_csv(dest)
    return tab_checks(df, df.columns[-1], [], r["problem"]), dest


def check_uci(r: dict, cache: Path) -> tuple[dict, Path]:
    uid = int(r["source_ref"].split(":")[1])
    meta = json.load(urllib.request.urlopen(f"https://archive.ics.uci.edu/api/dataset?id={uid}", timeout=120))["data"]
    url = meta.get("data_url")
    if not url:
        return {"fails": "", "status": "pending: UCI gives this one as an archive only; loader to write"}, None
    dest = fetch(url, cache / "uci" / f"{uid}.csv")
    df = pd.read_csv(dest, low_memory=False)
    if r["stratum"] == "ts_events":
        out = dict(rows=len(df), inputs=df.shape[1] - 1, fails="")
        if "class" in r["problem"] and r["target"] in df.columns:
            vc = df[r["target"]].value_counts()
            out["fails"] = "" if vc.min() * HOLDOUT >= 20 else "fewer than 20 events expected in the hold-out"
        return out, dest
    return tab_checks(df, r["target"], [], r["problem"]), dest


def adbench_file(cache: Path, name: str) -> Path | None:
    """Fetch one ADBench classical file (a blob-less clone, then that one blob)."""
    repo = cache / "ADBench"
    if not (repo / ".git").exists():
        subprocess.run(
            [
                "git",
                "clone",
                "-q",
                "--depth",
                "1",
                "--filter=blob:none",
                "--no-checkout",
                "https://github.com/Minqi824/ADBench",
                str(repo),
            ],
            check=True,
        )
    names = subprocess.run(
        ["git", "-C", str(repo), "ls-tree", "-r", "--name-only", "HEAD", "adbench/datasets/Classical"],
        capture_output=True,
        text=True,
        check=True,
    ).stdout.split()
    hits = [n for n in names if n.endswith(".npz") and Path(n).stem.split("_", 1)[-1].lower() == name.lower()]
    if not hits:
        return None
    subprocess.run(["git", "-C", str(repo), "checkout", "HEAD", "--", hits[0]], check=True)
    return repo / hits[0]


def check_adbench(r: dict, cache: Path) -> tuple[dict, Path]:
    path = adbench_file(cache, r["name"])
    if path is None:
        return {"fails": "file not found in ADBench"}, None
    d = np.load(path, allow_pickle=True)
    df = pd.DataFrame(d["X"])
    df["y"] = d["y"]
    return tab_checks(df, "y", [], "anomaly_detection"), path


def check_mtsbench(r: dict, cache: Path) -> tuple[dict, Path]:
    """mTSBench stores each series as a train and a test file; the series is the two in time order, and the
    hold-out is its last 15 %. Events = runs of anomalous rows."""
    name = r["name"]
    tree = get_json(MT_TREE + name + "?recursive=true")
    files = sorted(x["path"] for x in tree if x["type"] == "file" and x["path"].endswith(".csv"))
    series: dict[str, list[str]] = {}
    for f in files:
        key = f.rsplit("_", 1)[0] if f.endswith(("_train.csv", "_test.csv")) else f[:-4]
        series.setdefault(key, []).append(f)
    events, rows, last = 0, 0, None
    for parts in series.values():
        parts = sorted(parts, key=lambda f: (not f.endswith("_train.csv"), f))  # train first, then test
        ys = []
        for f in parts:
            dest = fetch(MT_FILE + f, cache / "mtsbench" / f)
            df = pd.read_csv(dest)
            lab = [c for c in df.columns if c.lower() in ("is_anomaly", "label", "anomaly")]
            ys.append(df[lab[0]].to_numpy().astype(int) if lab else np.zeros(len(df), int))
            last = dest
        y = np.concatenate(ys)
        tail = y[int(len(y) * (1 - HOLDOUT)) :]
        events += int(((tail[1:] == 1) & (tail[:-1] == 0)).sum() + (tail[:1] == 1).sum())
        rows += len(y)
    out = dict(rows=rows, series=len(series), holdout_events=events)
    out["fails"] = "" if events >= 20 else f"{events} anomaly events in the hold-out (under 20)"
    return out, last


def check_multilabel(r: dict, cache: Path) -> tuple[dict, Path]:
    if r["source"] == "UCI":
        uid = int(r["source_ref"].split(":")[1])
        meta = json.load(urllib.request.urlopen(f"https://archive.ics.uci.edu/api/dataset?id={uid}", timeout=120))
        dest = fetch(meta["data"]["data_url"], cache / "uci" / f"{uid}.csv")
        df = pd.read_csv(dest, low_memory=False)
        labs = [c for c in meta["data"]["target_col"] if df[c].nunique() <= 2]
        pos = (df[labs] > 0).sum()
        keep = int((pos >= 20).sum())
        out = dict(
            rows=len(df),
            rows_unique=len(df.drop_duplicates()),
            inputs=df.shape[1] - len(meta["data"]["target_col"]),
            labels=keep,
        )
        out["fails"] = (
            "" if keep >= 2 and out["rows_unique"] >= 500 else "fewer than 2 labels with 20 cases or 500 rows"
        )
        return out, dest
    if r["source"] != "MLC port":
        return {"fails": "", "status": f"pending: {r['source']} loader to write"}, None
    dest = fetch(ML_FILE + f"{r['name']}.csv", cache / "mlc" / f"{r['name']}.csv")
    df = pd.read_csv(dest)
    labs = [c for c in df.columns if c.endswith("__target")]
    pos = df[labs].sum()
    keep = int((pos >= 20).sum())
    out = dict(rows=len(df), rows_unique=len(df.drop_duplicates()), inputs=df.shape[1] - len(labs), labels=keep)
    out["fails"] = "" if keep >= 2 and out["rows_unique"] >= 500 else "fewer than 2 labels with 20 cases or 500 rows"
    return out, dest


# MedMNIST: Zenodo, the official host, refuses cloud traffic; the Hugging Face copy is used only because its
# MD5 sums equal those of the official medmnist package (medmnist/info.py, version 3.0.2).
MEDMNIST = {"breastmnist": "750601b1f35ba3300ea97c75c52ff8f6", "pneumoniamnist": "28209eda62fecd6e6a2d98b1501bb15f"}
MEDMNIST_COPY = "https://huggingface.co/datasets/albertvillanova/medmnist-v2/resolve/main/data/"


def check_medmnist(r: dict, cache: Path) -> tuple[dict, Path]:
    key = r["source_ref"].split("/")[-1].replace(".npz", "")
    dest = fetch(MEDMNIST_COPY + f"{key}.npz", cache / "medmnist" / f"{key}.npz")
    md5 = hashlib.md5(dest.read_bytes()).hexdigest()
    if md5 != MEDMNIST[key]:
        return {"fails": "", "status": f"pending: copy's MD5 {md5} differs from the official one"}, None
    d = np.load(dest)
    y = np.concatenate([d[k].ravel() for k in ("train_labels", "val_labels", "test_labels")])
    vc = pd.Series(y).value_counts()
    out = dict(rows=len(y), classes=len(vc), min_class=int(vc.min()), inputs="image 28x28 (32 embedding components)")
    out["fails"] = "" if len(y) >= 500 and vc.min() >= 20 else "under 500 images or a class under 20"
    return out, dest


PHYSIONET = "https://physionet.org/files/"


def check_ptbxl(r: dict, cache: Path) -> tuple[dict, Path]:
    import ast

    db = pd.read_csv(fetch(PHYSIONET + "ptb-xl/1.0.3/ptbxl_database.csv", cache / "ptbxl" / "ptbxl_database.csv"))
    scp_path = fetch(PHYSIONET + "ptb-xl/1.0.3/scp_statements.csv", cache / "ptbxl" / "scp_statements.csv")
    scp = pd.read_csv(scp_path, index_col=0)
    feat_path = fetch(PHYSIONET + "ptb-xl-plus/1.0.1/features/12sl_features.csv", cache / "ptbxl" / "12sl_features.csv")
    feats = pd.read_csv(feat_path, nrows=5)
    diag = scp[scp["diagnostic"] == 1]["diagnostic_class"]
    labels = db["scp_codes"].map(lambda c: {diag[k] for k in ast.literal_eval(c) if k in diag.index})
    counts = pd.Series([x for s_ in labels for x in s_]).value_counts()
    out = dict(
        rows=len(db),
        inputs=feats.shape[1] - 1,
        labels=int((counts >= 20).sum()),
        label_counts=json.dumps(counts.to_dict()),
    )
    fails = []
    if out["inputs"] > 300:
        fails.append("over 300 inputs")
    if out["labels"] < 2:
        fails.append("fewer than 2 labels with 20 cases")
    out["fails"] = "; ".join(fails)
    return out, feat_path


def check_by_family(r: dict, cache: Path) -> tuple[dict, Path]:
    if r["family"] == "ptb_xl":
        return check_ptbxl(r, cache)
    if r["source"] == "MedMNIST v2":
        return check_medmnist(r, cache)
    if r["family"] == "electricityloaddiagrams20112014":  # its inputs are 370 client series (UCI metadata)
        return {"fails": "370 client series as inputs (over 300)"}, None
    if r["family"] == "ham10000":
        return {
            "fails": "",
            "status": "pending: download by hand from Harvard Dataverse after accepting its terms",
        }, None
    if r["family"] == "pad_ufes_20":
        return {"fails": "", "status": "pending: data.mendeley.com is not allowed from this session"}, None
    return None, None


# amendment 2: where a stratum and its other domain have no eligible family left, the slot goes to this stratum
FALLBACK = {
    "ts_anomaly": "tab_anomaly",
    "ts_events": "tab_regression",
    "multilabel": "tab_binary",
    "multimodal": "tab_multiclass",
}

CHECKS = {
    "BeyondArena": check_beyondarena,
    "Grinsztajn et al.": check_grinsztajn,
    "UCI": check_uci,
    "ADBench": check_adbench,
    "mTSBench": check_mtsbench,
    "MLC port": check_multilabel,
}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", default=os.environ.get("IBALAB_CACHE", "/tmp/ibcache") + "/expansion")
    args = ap.parse_args()
    cache = Path(args.cache)
    draw = pd.read_csv(ROOT / "expansion" / "draw.csv")
    cand = pd.read_csv(ROOT / "expansion" / "candidates.csv")
    cand = cand[cand["ineligible"].isna() | (cand["ineligible"] == "")]
    info = {(r["stratum"], r["family"]): r for r in cand.to_dict("records")}
    taken = set(draw.loc[draw["assign"].isin(["development", "confirmation"]), "family"])
    out = []
    for (stratum, domain), cell in draw.groupby(["stratum", "domain"], sort=False):
        cell = cell.sort_values("rank")
        reserve = [f for f in cell.loc[cell["assign"] == "reserve", "family"]]
        for row in cell[cell["assign"].isin(["development", "confirmation"])].to_dict("records"):
            fam, replaced, stratum_used = row["family"], [], stratum
            while True:
                r = info[(stratum_used, fam)]
                fn = check_multilabel if stratum == "multilabel" else CHECKS.get(r["source"])
                try:
                    res, path = check_by_family(r, cache)
                    if res is None:
                        res, path = (
                            fn(r, cache) if fn else ({"fails": "", "status": f"pending: {r['source']} download"}, None)
                        )
                except Exception as e:  # unreachable host or unreadable file: kept pending, not replaced
                    res, path = {"fails": "", "status": f"pending: {type(e).__name__}: {str(e)[:80]}"}, None
                if not res.get("fails"):
                    break
                replaced.append(f"{fam} ({res['fails']})")
                nxt = [f for f in reserve if f not in taken]
                if not nxt and stratum_used == stratum:  # amendment 1: the other domain fills the slot
                    other = draw[
                        (draw["stratum"] == stratum) & (draw["domain"] != domain) & (draw["assign"] == "reserve")
                    ]
                    nxt = [f for f in other.sort_values("rank")["family"] if f not in taken]
                    if nxt:
                        replaced.append("slot filled from the other domain")
                if not nxt and stratum in FALLBACK:  # amendment 2 (rules.yaml): the nearest stratum fills the slot
                    alt = FALLBACK[stratum]
                    pool_ = draw[(draw["stratum"] == alt) & (draw["assign"] == "reserve")]
                    pool_ = pool_.assign(_d=(pool_["domain"] != domain)).sort_values(["_d", "rank"])
                    nxt = [f for f in pool_["family"] if f not in taken]
                    if nxt:
                        replaced.append(f"slot moved to {alt}")
                        stratum_used = alt
                if not nxt:
                    raise SystemExit(f"{stratum}/{domain}: reserve exhausted after {replaced}")
                fam = nxt[0]
                taken.add(fam)
            res = {k: v for k, v in res.items() if k != "fails"}
            out.append(
                dict(
                    pool=row["assign"],
                    stratum=stratum_used,
                    slot=stratum,
                    domain="medical" if bool(r.get("medical")) else "other",
                    family=fam,
                    name=r["name"],
                    source=r["source"],
                    source_ref=r["source_ref"],
                    problem=r["problem"],
                    target=r["target"],
                    domain_label=r.get("domain_label"),
                    licence=r.get("licence"),
                    group_on=r.get("group_on"),
                    time_on=r.get("time_on"),
                    status=res.pop("status", "checked"),
                    sha256=sha256(path) if path else None,
                    replaces="; ".join(replaced),
                    **res,
                )
            )
            print(
                out[-1]["pool"],
                stratum,
                domain,
                fam,
                out[-1]["status"],
                ("replaces " + out[-1]["replaces"]) if replaced else "",
                flush=True,
            )
    pd.DataFrame(out).to_csv(ROOT / "expansion" / "registry.csv", index=False)


if __name__ == "__main__":
    main()
