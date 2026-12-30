"""E42: does a count model on top of the IBA statements beat ridge on Seoul's hourly bike rentals? Development windows
only. The comparison, written before the first score: docs/results/E41_E44_PLAN.md.

    python -m ibalab.experiments run experiments/E42_bikes.yaml --jobs 4 --root local/results
    python scripts/e42_bikes.py --root local/results
"""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

from ibalab.data.sources import load
from ibalab.experiments import load_spec, summarise

OUT = Path("docs/results/E42")
MAIN = ("iba_poisson_C1", "iba_ridge")
PAIRS = [
    MAIN,
    ("iba_poisson", "iba_ridge"),
    ("linear_poisson", "linear_ridge"),
    ("iba_poisson_C1", "linear_poisson"),
    ("iba_ridge", "linear_ridge"),
    ("iba_ridge", "lightgbm"),
    ("iba_poisson_C1", "lightgbm_poisson"),
]


def chosen(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Squared error per hour for each model, every window with the setting that is best on the other windows."""
    loss = {r.variant: pd.read_parquet(p) for r, p in zip(df.itertuples(), df["_loss"])}
    rmse = pd.DataFrame({v: np.sqrt(x.groupby("split")["loss"].mean()) for v, x in loss.items()}).T
    pooled = {v: x.groupby("split")["loss"].agg(["sum", "count"]) for v, x in loss.items()}
    out, used = {}, []
    for model in sorted({v.split(".")[0] for v in loss}):
        mine = sorted(v for v in loss if v.split(".")[0] == model)
        parts = []
        for w in rmse.columns:
            score = {v: (g := pooled[v].drop(w).sum())["sum"] / g["count"] for v in mine}
            best = min(mine, key=score.get)
            parts.append(loss[best][loss[best]["split"] == w])
            used.append({"model": model, "window": w, "setting": best})
        out[model] = pd.concat(parts).set_index("row")["loss"].sort_index()
    out["iba_poisson_C1"] = loss["iba_poisson.C1"].set_index("row")["loss"].sort_index()
    return pd.DataFrame(out), pd.DataFrame(used)


def interval(E: pd.DataFrame, week: np.ndarray, a: str, b: str, n_boot: int = 10000, seed: int = 0):
    """RMSE of a minus RMSE of b with a 95 % interval, resampling whole weeks."""
    g = E[[a, b]].groupby(week)
    s, n = g.sum().to_numpy(), g.size().to_numpy()
    i = np.random.default_rng(seed).integers(0, len(n), (n_boot, len(n)))
    m = np.sqrt(s[i].sum(1) / n[i].sum(1)[:, None])
    d = np.sqrt(E[a].mean()) - np.sqrt(E[b].mean())
    return d, *np.quantile(m[:, 0] - m[:, 1], [0.025, 0.975])


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default="local/results")
    df = summarise(load_spec("experiments/E42_bikes.yaml"), ap.parse_args().root)
    E, used = chosen(df)
    assert E.notna().all().all()
    frame = load("expansion", dataset="seoul_bike_sharing_demand").df
    y, time = frame["__y"].to_numpy()[E.index], frame["__time"].iloc[E.index]
    week = ((time - time.min()).dt.days // 7).to_numpy()
    window = pd.read_parquet(df["_loss"].iloc[0]).set_index("row")["split"].loc[E.index]
    scores = np.sqrt(E.groupby(window.to_numpy()).mean()).T
    scores["all"] = np.sqrt(E.mean())
    scores["without_zero_hours"] = np.sqrt(E[y > 0].mean())
    dates = time.groupby(window.to_numpy()).agg(["min", "max", "size"])
    rows = []
    for a, b in PAIRS:
        for name, keep in (("all hours", y >= 0), ("without zero hours", y > 0)):
            d, lo, hi = interval(E[keep], week[keep], a, b)
            rows.append({"model": a, "minus": b, "hours": name, "difference": d, "low": lo, "high": hi})
    diff = pd.DataFrame(rows)
    OUT.mkdir(parents=True, exist_ok=True)
    scores.round(2).to_csv(OUT / "scores.csv", index_label="model")
    diff.round(2).to_csv(OUT / "differences.csv", index=False)
    used.to_csv(OUT / "settings_used.csv", index=False)
    print(dates.to_string(), f"\nzero hours {np.sum(y == 0)} of {len(y)}, mean {y.mean():.0f}, sd {y.std():.0f}")
    print(scores.round(1).to_string(), diff.round(1).to_string(index=False), sep="\n\n")
    cols = ["variant", "m_rmse", "m_poisson_deviance", "m_r2", "literals"]
    print(df[cols].sort_values("m_rmse").groupby(df["variant"].str.split(".").str[0]).head(3).round(2).to_string())
    print(used.to_string())
