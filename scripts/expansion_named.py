"""The named block of the expansion: the weekly panel of the IBA-DR paper, prepared like the drawn datasets.

Reads the panel files of github.com/aleksa-r/iba-interpretable at the commit named in expansion/rules.yaml and
checks each file's SHA-256 against it. One prepared dataset per series and task:

* inputs: the panel's weekly factors (raw weekly values, as the paper's factor file holds them) in the paper's
  eight groups, plus the series' own HAR terms (log realised variance over the past 1, 4 and 13 weeks) as a ninth;
* vol_1w (regression): log realised variance of the next week;
* loss_4w (binary): the 4-week compounded return of weeks t+1..t+4 below the 20 % quantile of the training
  returns. The prepared target is minus that return, and the study takes ``threshold_quantile: 0.8`` on it
  (minus a return above its 80 % quantile = the return below its 20 % quantile), so the cut uses training rows only;
* rows: the weeks with all three HAR terms; time order; the purge gap is the label's look-ahead (1 or 4 weeks);
* pairs (amendment 7, expansion/named_pairs.csv): each dataset names its partner of the same asset class in the other
  pool, whose development statements are carried over to it at confirmation.

Usage: python scripts/expansion_named.py [--repo DIR] [--cache DIR]
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
from pathlib import Path

import numpy as np
import pandas as pd
import yaml
from expansion_prepare import ROOT, sha256

HAR = (1, 4, 13)
TASKS = {
    "vol_1w": dict(kind="regression", h=1, text="log realised variance of the next week"),
    "loss_4w": dict(
        kind="binary",
        h=4,
        threshold_quantile=0.8,
        text="minus the 4-week compounded return of the next four weeks (loss if above the training "
        "80 % quantile, i.e. a return below the 20 % quantile)",
    ),
}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default="/home/claude/aleksa-r/iba-interpretable")
    ap.add_argument("--cache", default=os.environ.get("IBALAB_CACHE", "/tmp/ibcache") + "/expansion")
    args = ap.parse_args()
    rules = yaml.safe_load((ROOT / "expansion" / "rules.yaml").read_text())["named"]["iba_dr_weekly"]
    repo = Path(args.repo)
    head = subprocess.run(["git", "-C", str(repo), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    if head != rules["commit"]:
        raise SystemExit(f"iba-interpretable is at {head}, the rules name {rules['commit']}")
    for rel, digest in rules["files"].items():
        if sha256(repo / rel) != digest:
            raise SystemExit(f"{rel}: SHA-256 differs from the one in expansion/rules.yaml")
    fdir = repo / "data" / "panels" / "weekly_2026-11-11"
    factors = pd.read_csv(fdir / "factors.csv", index_col=0, parse_dates=True)
    dic = pd.read_csv(fdir / "factor_dictionary.csv")
    group_of = dict(zip(dic["code"], dic["group"], strict=True))
    label_of = dict(zip(dic["code"], dic["description"], strict=True))
    names = {
        "IR": "rates",
        "B": "credit",
        "V": "volatility",
        "AP": "equity_market",
        "ST": "equity_styles",
        "FX": "currencies",
        "COM": "commodities",
        "MC": "macro_and_stress",
    }
    out = Path(args.cache) / "prepared"
    out.mkdir(parents=True, exist_ok=True)
    pairs = pd.read_csv(ROOT / "expansion" / "named_pairs.csv")  # amendment 7: five classes a side, paired
    plan = []
    for pool, partner_pool in (("development", "confirmation"), ("confirmation", "development")):
        for p in pairs.to_dict("records"):
            plan += [(pool, p[pool], t, p[partner_pool], p["asset_class"]) for t in p["tasks"].split()]
    rows = []
    for pool, ser, task, partner, asset_class in plan:
        tdir = repo / "data" / "panels" / ("weekly_dev_2026-11-13" if pool == "development" else "weekly_confirmation")
        rv = pd.read_csv(tdir / "rv.csv", index_col=0, parse_dates=True)[ser].astype(float)
        ret = pd.read_csv(tdir / "returns.csv", index_col=0, parse_dates=True)[ser].astype(float)
        idx = factors.index.intersection(rv.index)
        df = factors.loc[idx].copy()
        df.columns = [c for c in df.columns]
        for k in HAR:
            df[f"har_{k}w"] = np.log(rv.loc[idx].rolling(k, min_periods=k).sum())
        t = TASKS[task]
        if task == "vol_1w":
            y = np.log(rv.loc[idx]).shift(-1)
        else:
            lr = np.log1p(ret.loc[idx].clip(lower=-1 + 1e-9))
            y = -(np.exp(lr.rolling(4, min_periods=4).sum().shift(-4)) - 1.0)
        df["__y"] = y
        df["__time"] = idx
        df = df[df[[f"har_{k}w" for k in HAR]].notna().all(axis=1)].reset_index(drop=True)
        name = f"iba_dr_{ser.lower().replace('^', '')}_{task}"
        inputs = [c for c in df.columns if not c.startswith("__")]
        p = out / f"{name}.parquet"
        df.to_parquet(p, index=False)
        groups = {}
        for c in inputs:
            groups.setdefault(names[group_of[c]] if c in group_of else "own_volatility_har", []).append(c)
        meta = dict(
            name=name,
            title=f"IBA-DR weekly panel: {ser}, {task}",
            pool=pool,
            stratum="named: IBA-DR paper",
            domain="other",
            source="iba-interpretable",
            source_ref=f"github.com/aleksa-r/iba-interpretable@{rules['commit']}",
            licence="as the paper's repository (data from FRED, Kenneth French's library, Yahoo)",
            url="https://github.com/aleksa-r/iba-interpretable",
            kind=t["kind"],
            target=t["text"],
            threshold_quantile=t.get("threshold_quantile"),
            label_span=t["h"],
            labels=[],
            inputs=inputs,
            categorical=[],
            source_groups=groups,
            asset_class=asset_class,
            partner=f"iba_dr_{partner.lower().replace('^', '')}_{task}",
            grouped=False,
            time_series=True,
            time_features=True,
            entities=False,
            rows_raw=len(idx),
            rows=len(df),
            rows_unique=len(df),
            cap="all rows",
            descriptions={c: label_of[c] for c in inputs if c in label_of}
            | {f"har_{k}w": f"log realised variance of {ser} over the past {k} week(s)" for k in HAR},
            notes=[
                f"{len(factors.columns)} weekly factors in 8 groups plus 3 HAR terms (rules.yaml said 31 factors; "
                "the factor file has 32 and all are used, as in the paper)"
            ],
            source_sha256=rules["files"],
            fails="",
        )
        meta["sha256"] = sha256(p)
        (out / f"{name}.json").write_text(json.dumps(meta, indent=1, default=str))
        rows.append(
            dict(
                pool=pool,
                name=name,
                title=meta["title"],
                kind=t["kind"],
                rows=len(df),
                inputs=len(inputs),
                categorical=0,
                cap="all rows",
                fails="",
                sha256=meta["sha256"],
            )
        )
        print(pool, name, len(df), "weeks,", len(inputs), "inputs", flush=True)
    p = ROOT / "expansion" / "prepared.csv"
    old = pd.read_csv(p) if p.exists() else pd.DataFrame()
    new = pd.DataFrame(rows)
    if not old.empty:
        old = old[~old["name"].isin(new["name"])]
    pd.concat([old, new]).sort_values(["pool", "name"]).to_csv(p, index=False)


if __name__ == "__main__":
    main()
