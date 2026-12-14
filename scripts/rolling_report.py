"""Summarise the rolling confirmation (E13): the primary metric per held-out window, its mean and spread, and in
how many windows each set-up beats the default IBA model and the best raw-variable model.

    python scripts/rolling_report.py --root results   # writes docs/results/E13_rolling_summary.{md,csv}
"""

from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

from ibalab.evaluation import HIGHER_IS_BETTER
from ibalab.experiments import load_spec, summarise

ROOT = Path(__file__).resolve().parents[1]
RAW = ["raw_linear", "raw_lightgbm", "raw_xgboost"]
RAW += [f"{r}_tuned" for r in RAW]  # tuned in development (E19), where they exist


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default="results")
    ap.add_argument("--spec", default=str(ROOT / "experiments" / "E13_rolling.yaml"))
    ap.add_argument("--out", default=str(ROOT / "docs" / "results" / "E13_rolling_summary"))
    a = ap.parse_args()
    df = summarise(load_spec(a.spec), a.root)
    rows = []
    for _, r in df.iterrows():
        for i, sm in enumerate(r["_split_metrics"]):
            # a window without a single event (e.g. no frost in summer) says nothing about a classifier: left out
            empty = sm.get("base_rate") is not None and sm["base_rate"] in (0, 1)
            rows.append(
                {"dataset": r.dataset, "variant": r.variant, "window": i, "value": np.nan if empty else sm[r.primary]}
            )
    w = pd.DataFrame(rows)
    prim = df.groupby("dataset")["primary"].first()
    out, lines = [], ["# E13 rolling confirmation: three held-out windows", ""]
    lines += [
        "Mean and spread (sd) of the primary metric over the windows; *beats default* and *beats raw* count the "
        "windows in which the set-up is better than the default IBA model and than the best raw-variable model "
        "(linear, LightGBM, XGBoost, standard or tuned in E19) of that window. Windows without a single event "
        "(or without a single non-event) "
        "are left blank: they say nothing about a classifier.",
        "",
    ]
    for ds, g in w.groupby("dataset", sort=False):
        hi = prim[ds] in HIGHER_IS_BETTER
        piv = g.pivot_table(index="variant", columns="window", values="value")
        better = (lambda a, b: a > b) if hi else (lambda a, b: a < b)
        default = piv.loc["default_iba"] if "default_iba" in piv.index else None
        raws = piv.loc[[v for v in RAW if v in piv.index]]
        best_raw = raws.max() if hi else raws.min()
        lines += [
            f"## {ds} — {prim[ds]} ({'higher' if hi else 'lower'} is better)",
            "",
            "| set-up | "
            + " | ".join(f"window {c + 1}" for c in piv.columns)
            + " | mean | sd | beats default | beats raw |",
            "|---|" + "---|" * (len(piv.columns) + 4),
        ]
        order = piv.mean(axis=1).sort_values(ascending=not hi).index
        for v in order:
            vals = piv.loc[v]
            n_def = int(better(vals, default).sum()) if default is not None and v != "default_iba" else None
            n_raw = int(better(vals, best_raw).sum()) if v not in RAW else None
            k = int(vals.notna().sum())
            lines.append(
                f"| {v} | "
                + " | ".join("" if np.isnan(x) else f"{x:.4f}" for x in vals)
                + f" | {vals.mean():.4f} | {vals.std():.4f} | "
                + ("" if n_def is None else f"{n_def}/{k}")
                + " | "
                + ("" if n_raw is None else f"{n_raw}/{k}")
                + " |"
            )
            out.append(
                {
                    "dataset": ds,
                    "variant": v,
                    "primary": prim[ds],
                    "mean": vals.mean(),
                    "sd": vals.std(),
                    "windows": k,
                    "beats_default": n_def,
                    "beats_raw": n_raw,
                    **{f"window_{c + 1}": vals[c] for c in piv.columns},
                }
            )
        lines.append("")
    Path(a.out + ".md").write_text("\n".join(lines))
    pd.DataFrame(out).to_csv(a.out + ".csv", index=False)
    print(a.out + ".md")


if __name__ == "__main__":
    main()
