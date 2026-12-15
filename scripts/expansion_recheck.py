"""Amendment 4: redo the time-series anomaly slots with the corrected check, before any model is run on them.

The first check (expansion_check.py) read an mTSBench series as its train and test files and left out the
validation file in between, and it counted the hold-out's anomaly events before the 50,000-row cap. Here a series
is its train, validation and test files in that order, the cap takes an equal number of last rows from each series
(as expansion_prepare.py does), and the events are counted in the last 15 % of each capped series. The slots that
were drawn for the ts_anomaly stratum are then filled again exactly as the registry's rules say: the cell's draw
order, then its reserve, then the other domain's reserve (amendment 1), then the nearest stratum, tab_anomaly, same
domain first (amendment 2). Uses labels only. Rewrites those rows of expansion/registry.csv.

Usage: python scripts/expansion_recheck.py [--cache DIR]
"""

from __future__ import annotations

import argparse
import os
import re
from pathlib import Path

import numpy as np
import pandas as pd
from expansion_prepare import CAP, HOLDOUT, ROOT, chk


def ts_events(name: str, cache: Path) -> tuple[dict, Path | None]:
    tree = chk.get_json(chk.MT_TREE + name + "?recursive=true")
    files = sorted(x["path"] for x in tree if x["type"] == "file" and x["path"].endswith(".csv"))
    series: dict[str, list[str]] = {}
    for f in files:
        m = re.match(r"(.*)_(train|val|test)\.csv$", f)
        series.setdefault(m.group(1) if m else f[:-4], []).append(f)
    order = {"train": 0, "val": 1, "test": 2}
    per = int(np.ceil(CAP / len(series)))
    labels, last = [], None
    for fs in series.values():
        fs = sorted(fs, key=lambda f: order.get(re.sub(r".*_(train|val|test)\.csv$", r"\1", f), 3))
        ys = []
        for f in fs:
            last = chk.fetch(chk.MT_FILE + f, cache / "mtsbench" / f)
            d = pd.read_csv(
                last, usecols=lambda c: c.strip().lower() in ("is_anomaly", "label", "anomaly", "timestamp")
            )
            lab = [c for c in d.columns if c.strip().lower() != "timestamp"]
            if lab:
                ys.append(d[lab[0]].to_numpy().astype(int))
            else:  # no label column: no anomaly marked (as in expansion_check.py)
                ys.append(np.zeros(len(pd.read_csv(last, usecols=[0])), int))
        labels.append(np.concatenate(ys))  # files in order (some number their rows from 1 again)
    if sum(len(y) for y in labels) > CAP:  # the cap, as in expansion_prepare.py
        labels = [y[-per:] for y in labels]
    events, rows = 0, 0
    for y in labels:
        tail = y[int(len(y) * (1 - HOLDOUT)) :]
        events += int(((tail[1:] == 1) & (tail[:-1] == 0)).sum() + (tail[:1] == 1).sum())
        rows += len(y)
    out = dict(rows=rows, series=len(series), holdout_events=events)
    out["fails"] = "" if events >= 20 else f"{events} anomaly events in the hold-out after the cap (under 20)"
    return out, last


def tab_anomaly(r: dict, cache: Path) -> tuple[dict, Path | None]:
    out, path = chk.check_adbench(r, cache)
    if not out.get("fails") and out.get("rows", 0) > CAP:  # a stratified sample of 50,000 keeps the share
        kept = out["min_class"] * CAP / out["rows"]
        if kept * HOLDOUT < 20:
            out["fails"] = f"about {kept:.0f} anomalies after the cap: under 20 expected in the hold-out"
    return out, path


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", default=os.environ.get("IBALAB_CACHE", "/tmp/ibcache") + "/expansion")
    args = ap.parse_args()
    cache = Path(args.cache)
    reg = pd.read_csv(ROOT / "expansion" / "registry.csv")
    draw = pd.read_csv(ROOT / "expansion" / "draw.csv")
    cand = pd.read_csv(ROOT / "expansion" / "candidates.csv")
    cand = cand[cand["ineligible"].isna() | (cand["ineligible"] == "")]
    info = {(r["stratum"], r["family"]): r for r in cand.to_dict("records")}
    keep = reg[reg["slot"] != "ts_anomaly"]
    taken = set(keep["family"]) | set(draw.loc[draw["assign"].isin(["development", "confirmation"]), "family"])
    new = []
    for (stratum, domain), cell in draw[draw["stratum"] == "ts_anomaly"].groupby(["stratum", "domain"], sort=False):
        cell = cell.sort_values("rank")
        reserve = list(cell.loc[cell["assign"] == "reserve", "family"])
        for row in cell[cell["assign"].isin(["development", "confirmation"])].to_dict("records"):
            fam, replaced, used = row["family"], [], stratum
            while True:
                r = info[(used, fam)]
                res, path = ts_events(r["name"], cache) if used == "ts_anomaly" else tab_anomaly(r, cache)
                print(f"  {row['assign']:12} {domain:7} {used:11} {fam:18} {res.get('fails') or 'passes'}", flush=True)
                if not res.get("fails"):
                    break
                replaced.append(f"{fam} ({res['fails']})")
                nxt = [f for f in reserve if f not in taken]
                if not nxt and used == "ts_anomaly":  # amendment 1
                    other = draw[
                        (draw["stratum"] == stratum) & (draw["domain"] != domain) & (draw["assign"] == "reserve")
                    ]
                    nxt = [f for f in other.sort_values("rank")["family"] if f not in taken]
                    if nxt:
                        replaced.append("slot filled from the other domain")
                if not nxt:  # amendment 2
                    alt = chk.FALLBACK[stratum]
                    pool_ = draw[(draw["stratum"] == alt) & (draw["assign"] == "reserve")]
                    pool_ = pool_.assign(_d=(pool_["domain"] != domain)).sort_values(["_d", "rank"])
                    nxt = [f for f in pool_["family"] if f not in taken]
                    if nxt and used != alt:
                        replaced.append(f"slot moved to {alt}")
                    used = alt
                if not nxt:
                    raise SystemExit(f"{stratum}/{domain}: reserve exhausted after {replaced}")
                fam = nxt[0]
                taken.add(fam)
            res = {k: v for k, v in res.items() if k != "fails"}
            new.append(
                dict(
                    pool=row["assign"],
                    stratum=used,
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
                    status="checked",
                    sha256=chk.sha256(path) if path else None,
                    replaces="; ".join(
                        ["amendment 4 (series with their validation part; cap before the check)"] + replaced
                    ),
                    **res,
                )
            )
            print(f"{row['assign']} ts_anomaly/{domain} -> {fam} ({used})", flush=True)
    out = pd.concat([keep, pd.DataFrame(new)], ignore_index=True)
    out.to_csv(ROOT / "expansion" / "registry.csv", index=False)


if __name__ == "__main__":
    main()
