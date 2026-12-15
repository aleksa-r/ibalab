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


def fetch(url: str, dest: Path) -> Path:
    if not (dest.exists() and dest.stat().st_size > 0):
        dest.parent.mkdir(parents=True, exist_ok=True)
        urllib.request.urlretrieve(url, dest)
    return dest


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


def adbench_files(cache: Path) -> Path:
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
                "--sparse",
                "https://github.com/Minqi824/ADBench",
                str(repo),
            ],
            check=True,
        )
        subprocess.run(["git", "-C", str(repo), "sparse-checkout", "set", "adbench/datasets/Classical"], check=True)
    return repo / "adbench" / "datasets" / "Classical"


def check_adbench(r: dict, cache: Path) -> tuple[dict, Path]:
    folder = adbench_files(cache)
    hits = [p for p in folder.glob("*.npz") if p.stem.split("_", 1)[-1].lower() == r["name"].lower()]
    if not hits:
        return {"fails": "file not found in ADBench"}, None
    d = np.load(hits[0], allow_pickle=True)
    X, y = d["X"], d["y"]
    df = pd.DataFrame(X)
    df["y"] = y
    out = tab_checks(df, "y", [], "anomaly_detection")
    return out, hits[0]


def check_mtsbench(r: dict, cache: Path) -> tuple[dict, Path]:
    name = r["name"]
    tree = json.load(urllib.request.urlopen(MT_TREE + name + "?recursive=true", timeout=120))
    files = [x for x in tree if x["type"] == "file" and x["path"].endswith(".csv")]
    events, rows, last = 0, 0, None
    for x in files:
        dest = fetch(MT_FILE + x["path"], cache / "mtsbench" / x["path"])
        df = pd.read_csv(dest)
        lab = [c for c in df.columns if c.lower() in ("is_anomaly", "label", "anomaly")]
        if not lab:
            continue
        yv = df[lab[0]].to_numpy().astype(int)
        tail = yv[int(len(yv) * (1 - HOLDOUT)) :]
        events += int(((tail[1:] == 1) & (tail[:-1] == 0)).sum() + (tail[:1] == 1).sum())
        rows += len(df)
        last = dest
    out = dict(rows=rows, series=len(files), holdout_events=events)
    out["fails"] = "" if events >= 20 else "fewer than 20 anomaly events in the hold-out"
    return out, last


def check_multilabel(r: dict, cache: Path) -> tuple[dict, Path]:
    if r["source"] != "MLC port":
        return {"fails": "", "status": "pending: multi-label loader to write"}, None
    dest = fetch(ML_FILE + f"{r['name']}.csv", cache / "mlc" / f"{r['name']}.csv")
    df = pd.read_csv(dest)
    labs = [c for c in df.columns if c.endswith("__target")]
    pos = df[labs].sum()
    keep = int((pos >= 20).sum())
    out = dict(rows=len(df), rows_unique=len(df.drop_duplicates()), inputs=df.shape[1] - len(labs), labels=keep)
    out["fails"] = "" if keep >= 2 and out["rows_unique"] >= 500 else "fewer than 2 labels with 20 cases or 500 rows"
    return out, dest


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
            fam, replaced = row["family"], []
            while True:
                r = info[(stratum, fam)]
                fn = CHECKS.get(r["source"])
                try:
                    res, path = (
                        fn(r, cache) if fn else ({"fails": "", "status": f"pending: {r['source']} download"}, None)
                    )
                except Exception as e:  # unreachable host or unreadable file: kept pending, not replaced
                    res, path = {"fails": "", "status": f"pending: {type(e).__name__}: {str(e)[:80]}"}, None
                if not res.get("fails"):
                    break
                replaced.append(f"{fam} ({res['fails']})")
                nxt = [f for f in reserve if f not in taken]
                if not nxt:
                    raise SystemExit(f"{stratum}/{domain}: reserve exhausted")
                fam = nxt[0]
                taken.add(fam)
            res = {k: v for k, v in res.items() if k != "fails"}
            out.append(
                dict(
                    pool=row["assign"],
                    stratum=stratum,
                    domain=domain,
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
