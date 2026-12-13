"""Summarise a tuning grid (E9): the best set-ups per task, and how much each design axis matters.

    python scripts/tuning_report.py docs/results/E9_tuning_development.csv \
        --out docs/results/E9_tuning_summary.md

Variant names are ``scaler.groups.literals.estimator.<last axis>`` as built by the E9 grid; the last part is the
transformation recipe or, for the multimodal tasks, the embedding mode.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd

HIGHER = {"pr_auc", "roc_auc", "accuracy", "balanced_accuracy", "macro_f1", "f1", "skill", "r2"}
AXES = ["scaler", "groups", "literals", "model", "last"]


def load(paths: list[str]) -> pd.DataFrame:
    df = pd.concat([pd.read_csv(p) for p in paths], ignore_index=True)
    df = df.drop_duplicates(subset=["dataset", "variant"], keep="first").rename(columns={"literals": "literals_used"})
    parts = df["variant"].str.split(".", expand=True)
    parts.columns = AXES[: parts.shape[1]]
    df = pd.concat([df, parts], axis=1)
    # score: relative to the task's best value, so tasks with different metrics can be pooled (0 = best)
    out = []
    for _, g in df.groupby("dataset"):
        g = g.copy()
        hi = g["primary"].iloc[0] in HIGHER
        best = g["value"].max() if hi else g["value"].min()
        g["regret_%"] = 100 * ((best - g["value"]) / abs(best) if hi else (g["value"] - best) / abs(best))
        out.append(g)
    return pd.concat(out, ignore_index=True)


def report(df: pd.DataFrame, top: int = 5) -> str:
    lines = [
        "# Round 2, stage A: tuned IBA set-ups per task (development splits)",
        "",
        "Regret = how far a set-up is from the task's best set-up, in % of the metric (0 = best).",
        "",
    ]
    lines += [
        "## Best set-up per task",
        "",
        "Readable = a linear model on grouped formulas (one coefficient per group statement); the overall best "
        "may use LightGBM on top or one-variable groups.",
        "",
        "| task | metric | default | best readable | readable set-up | best overall | overall set-up |",
        "|---|---|---|---|---|---|---|",
    ]
    for ds, g in df.groupby("dataset", sort=False):
        hi = g["primary"].iloc[0] in HIGHER
        g = g.sort_values("value", ascending=not hi)
        b = g.iloc[0]
        d = g[(g.scaler == "rank") & (g.groups == "expert") & (g.literals == "L2") & (g.model == "linear")]
        dv_best_tf = (d["value"].max() if hi else d["value"].min()) if len(d) else float("nan")
        rd = g[(g.model == "linear") & (g.groups != "singletons")]
        rv, rn = (rd.value.iloc[0], rd.variant.iloc[0]) if len(rd) else (float("nan"), "")
        lines.append(f"| {ds} | {b.primary} | {dv_best_tf:.4f} | {rv:.4f} | `{rn}` | {b.value:.4f} | `{b.variant}` |")
    lines += [
        "",
        "Default = rank predicates, expert groups, two literals, linear model (best of its transformation "
        "recipes or embedding modes).",
        "",
    ]
    lines += [
        "## How much each choice matters",
        "",
        "Mean regret (%) of every set-up that uses the option, per task: lower is better. The best option "
        "of each axis is in bold.",
        "",
    ]
    for axis in AXES:
        if axis not in df:
            continue
        piv = df.pivot_table(index="dataset", columns=axis, values="regret_%", aggfunc="mean")
        lines += [f"**{axis}**", "", "| task | " + " | ".join(piv.columns) + " |", "|---|" + "---|" * len(piv.columns)]
        for ds, r in piv.iterrows():
            best = r.idxmin()
            cells = [("" if pd.isna(v) else (f"**{v:.1f}**" if c == best else f"{v:.1f}")) for c, v in r.items()]
            lines.append(f"| {ds} | " + " | ".join(cells) + " |")
        lines.append("")
    lines += ["## Top set-ups per task", ""]
    for ds, g in df.groupby("dataset", sort=False):
        hi = g["primary"].iloc[0] in HIGHER
        g = g.sort_values("value", ascending=not hi).head(top)
        lines += [
            f"**{ds}** ({g.primary.iloc[0]})",
            "",
            "| set-up | value | regret % | literals used | seconds |",
            "|---|---|---|---|---|",
        ]
        for _, r in g.iterrows():
            lit = "" if pd.isna(r.literals_used) else f"{r.literals_used:.1f}"
            lines.append(f"| `{r.variant}` | {r.value:.4f} | {r['regret_%']:.2f} | {lit} | {r.seconds:.0f} |")
        lines.append("")
    return "\n".join(lines)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("csv", nargs="+")
    ap.add_argument("--out", required=True)
    ap.add_argument("--top", type=int, default=5)
    a = ap.parse_args()
    df = load(a.csv)
    Path(a.out).write_text(report(df, a.top))
    df.to_csv(Path(a.out).with_suffix(".csv"), index=False)
    print(a.out)


if __name__ == "__main__":
    main()
