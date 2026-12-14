"""Are the time-series variables stationary, and are any of them cointegrated within their group?

Answers whether cointegration should join correlation in ibalab: cointegration only concerns non-stationary (I(1))
series, so the check first asks how many variables and targets are non-stationary at all. Uses the development part
of each series only (the first 85 %), an augmented Dickey–Fuller test with a constant (lags 12·(n/100)^¼, at most 24)
and, for pairs of non-stationary variables in the same expert group, the Engle–Granger test. For blocked or
multi-entity data the longest block is tested. Writes docs/results/stationarity.csv.

    python scripts/stationarity.py
"""

from __future__ import annotations

import itertools
from pathlib import Path

import numpy as np
import pandas as pd

from ibalab.data import load

ADF_5 = -2.86  # MacKinnon 5 % critical value, constant, large n
EG_5 = -3.34  # Engle–Granger 5 % critical value, two variables, constant
DATASETS = ["ett", "ett2", "jena", "beijing", "appliances", "occupancy", "skab", "smd", "psm", "skippd", "stocknet"]
TARGETS = {  # target columns of the tasks built on each dataset (levels; the tasks predict changes or events)
    "ett": ["OT"],
    "ett2": ["OT"],
    "jena": ["T"],
    "beijing": ["TEMP"],
    "appliances": ["Appliances"],
}
OUT = Path("docs/results/stationarity.csv")


def adf_t(y: np.ndarray, constant: bool = True) -> float:
    """t statistic of the augmented Dickey–Fuller regression."""
    y = y[np.isfinite(y)]
    n = len(y)
    if n < 50 or np.nanstd(y) == 0:
        return np.nan
    p = min(24, int(12 * (n / 100) ** 0.25))
    dy = np.diff(y)
    rows = len(dy) - p
    cols = [y[p:-1]] + [dy[p - i : len(dy) - i] for i in range(1, p + 1)]
    if constant:
        cols.append(np.ones(rows))
    X = np.column_stack(cols)
    target = dy[p:]
    beta, *_ = np.linalg.lstsq(X, target, rcond=None)
    resid = target - X @ beta
    s2 = resid @ resid / (rows - X.shape[1])
    cov = s2 * np.linalg.pinv(X.T @ X)
    return float(beta[0] / np.sqrt(cov[0, 0]))


def longest_block(frame) -> np.ndarray:
    g = frame.entities if frame.entities is not None else frame.blocks
    if g is None:
        return np.arange(len(frame))
    g = pd.Series(np.asarray(g))
    top = g.value_counts().index[0]
    return np.flatnonzero(g.to_numpy() == top)


def main() -> None:
    rows = []
    for name in DATASETS:
        try:
            frame = load(name)
        except Exception as e:  # noqa: BLE001 - a missing optional dataset is reported, not fatal
            print(f"{name}: skipped ({e})")
            continue
        idx = longest_block(frame)
        idx = idx[: int(0.85 * len(idx))]
        df = frame.df.iloc[idx]
        group_of = {c: g for g, cols in frame.groups.items() for c in cols}
        numeric = [c for c in frame.features if c in df and pd.api.types.is_numeric_dtype(df[c])]
        stat = {}
        for c in dict.fromkeys(numeric + [t for t in TARGETS.get(name, []) if t in df]):
            v = df[c].to_numpy(float)
            if np.unique(v[np.isfinite(v)]).size < 10:  # binary flags, counts with few values
                continue
            t = adf_t(v)
            stat[c] = t
            rows.append(
                {
                    "dataset": name,
                    "variable": c,
                    "role": "target" if c in TARGETS.get(name, []) else "input",
                    "group": group_of.get(c, ""),
                    "adf_t": round(t, 2),
                    "non_stationary": bool(t > ADF_5),
                    "cointegrated_with": "",
                }
            )
        # Engle–Granger within each group, for pairs of non-stationary inputs
        coint: dict[str, list[str]] = {}
        for _g, cols in frame.groups.items():
            i1 = [c for c in cols if c in stat and stat[c] > ADF_5]
            for a, b in itertools.combinations(i1, 2):
                x, y = df[a].to_numpy(float), df[b].to_numpy(float)
                ok = np.isfinite(x) & np.isfinite(y)
                X = np.column_stack([x[ok], np.ones(ok.sum())])
                beta, *_ = np.linalg.lstsq(X, y[ok], rcond=None)
                if adf_t(y[ok] - X @ beta, constant=False) < EG_5:
                    coint.setdefault(a, []).append(b)
                    coint.setdefault(b, []).append(a)
        for r in rows:
            if r["dataset"] == name and r["variable"] in coint:
                r["cointegrated_with"] = " ".join(coint[r["variable"]])
        print(f"{name}: {sum(r['dataset'] == name for r in rows)} variables tested")
    out = pd.DataFrame(rows)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    out.to_csv(OUT, index=False)
    inputs = out[out.role == "input"]
    summary = inputs.groupby("dataset").agg(
        variables=("variable", "size"),
        non_stationary=("non_stationary", "sum"),
        cointegrated=("cointegrated_with", lambda s: int((s != "").sum())),
    )
    print(summary.to_string())
    print(out[out.role == "target"][["dataset", "variable", "adf_t", "non_stationary"]].to_string(index=False))


if __name__ == "__main__":
    main()
