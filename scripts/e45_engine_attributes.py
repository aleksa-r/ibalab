"""E45: do finer cuts, several cuts per variable or "about" attributes help IBA on NASA's jet engines? Training engines
of FD001 and FD003 only. The rule, written before the first score: docs/results/E45_ENGINE_ATTRIBUTES.md.

    python -m ibalab.experiments run experiments/E45_engine_attributes.yaml --jobs 4 --root local/results
    python scripts/e45_engine_attributes.py --root local/results
"""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

from ibalab.data.sources import load
from ibalab.experiments import load_spec, summarise

SPEC = "experiments/E45_engine_attributes.yaml"
OUT = Path("docs/results/E45")
SETS = {"engines_fd001": "FD001", "engines_fd003": "FD003"}
PLANNED = [("no_cuts", "base"), ("fine", "base"), ("cuts3", "fine"), ("about", "fine"), ("cuts3_about", "fine")]
OTHER = [("cuts3_about", "base"), ("cuts3", "base"), ("base", "linear_cox"), ("base", "lightgbm")]


def per_engine(df: pd.DataFrame) -> dict:
    """For each set and variant: the sum of squared errors and the number of flights of every training engine."""
    out = {}
    for d, subset in SETS.items():
        engine = load("cmapss", subset=subset).df["engine"]
        for r in df[df["dataset"] == d].itertuples():
            loss = pd.read_parquet(r[df.columns.get_loc("_loss") + 1]).set_index("row")["loss"]
            g = loss.groupby(engine.loc[loss.index].to_numpy()).agg(["sum", "count"])
            assert len(g) == 100 and np.isclose(np.sqrt(g["sum"].sum() / g["count"].sum()), r.m_rmse, atol=0.5), r
            out[d, r.variant] = g
    return out


def compare(e: dict, n_boot: int = 10000, seed: int = 0) -> pd.DataFrame:
    """RMSE differences with 95 % intervals, resampling whole engines within a set (the same draws everywhere)."""
    rng = np.random.default_rng(seed)
    draws = {d: rng.integers(0, 100, (n_boot, 100)) for d in SETS}
    rows = []
    for planned, pairs in ((True, PLANNED), (False, OTHER)):
        for v, ref in pairs:
            row = {"variant": v, "minus": ref, "planned": planned}
            for label, scope in (("FD001", ["engines_fd001"]), ("FD003", ["engines_fd003"]), ("both", list(SETS))):

                def rmse(name, boot, scope=scope):
                    parts = [(e[d, name]["sum"].to_numpy(), e[d, name]["count"].to_numpy(), draws[d]) for d in scope]
                    if boot:
                        return np.sqrt(sum(s[i].sum(1) for s, _, i in parts) / sum(n[i].sum(1) for _, n, i in parts))
                    return np.sqrt(sum(s.sum() for s, _, _ in parts) / sum(n.sum() for _, n, _ in parts))

                row[label] = rmse(v, False) - rmse(ref, False)
                row[f"{label}_low"], row[f"{label}_high"] = np.quantile(rmse(v, True) - rmse(ref, True), [0.025, 0.975])
            row["helps"] = bool(row["FD001"] < 0 and row["FD003"] < 0 and row["both_high"] < 0)
            rows.append(row)
    return pd.DataFrame(rows)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default="local/results")
    df = summarise(load_spec(SPEC), ap.parse_args().root)
    e = per_engine(df)
    scores = df.pivot(index="variant", columns="dataset", values=["m_rmse", "m_concordance", "literals"])
    scores.columns = [f"{m.removeprefix('m_')}_{SETS[d]}" for m, d in scores.columns]
    n = {v: [e[d, v] for d in SETS] for v in scores.index}
    scores["rmse_both"] = [
        np.sqrt(sum(g["sum"].sum() for g in n[v]) / sum(g["count"].sum() for g in n[v])) for v in scores.index
    ]
    out = compare(e)
    OUT.mkdir(parents=True, exist_ok=True)
    scores.round(4).to_csv(OUT / "scores.csv")
    out.round(4).to_csv(OUT / "differences.csv", index=False)
    print(scores.round(3).to_string(), out.round(2).to_string(index=False), sep="\n\n")
