"""Write the README's "Results at a glance" table from the result files, so the README cannot drift from them.

Held-out (confirmation) numbers of E12 (tuned set-ups, first datasets) and E15 (fixed recipe, second datasets),
with the spread over three rolling windows (E13) for the readable IBA model. Search set-ups are the mean over
their three seeds. Replaces the text between the markers <!-- glance:start --> and <!-- glance:end -->.

    python scripts/results_glance.py
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RES = ROOT / "docs" / "results"
HIGHER = {"pr_auc", "roc_auc", "accuracy", "balanced_accuracy", "macro_f1", "f1", "skill", "r2"}
METRIC = {"log_loss": "log loss ↓", "rmse": "RMSE ↓", "pr_auc": "PR-AUC ↑"}
INTERP = {"raw_lasso": "lasso", "raw_ebm": "EBM", "raw_tree": "tree", "raw_rulefit": "RuleFit", "raw_symreg": "SR"}


def table() -> str:
    parts = []
    for f, source in (
        ("E12_confirmation_confirmation.csv", "E12"),
        ("E15_second_datasets_confirmation_confirmation.csv", "E15"),
    ):
        if (RES / f).exists():
            parts.append(pd.read_csv(RES / f).assign(source=source))
    df = pd.concat(parts, ignore_index=True)
    df["family"] = df["variant"].str.replace(r"_s\d+$", "", regex=True)
    res = df.groupby(["source", "dataset", "family", "primary"], as_index=False, sort=False)["value"].mean()
    roll = pd.read_csv(RES / "E13_rolling_summary.csv") if (RES / "E13_rolling_summary.csv").exists() else None
    head = (
        "| task | metric | IBA default | IBA readable | IBA overall | readable, 3 windows "
        "| best other interpretable ¹ | raw linear | raw boosted ¹ |"
    )
    lines = [head, "|---|---|---|---|---|---|---|---|---|"]
    for (source, ds), g in res.groupby(["source", "dataset"], sort=False):
        v = dict(zip(g.family, g.value))
        prim = g.primary.iloc[0]
        hi = prim in HIGHER
        pick = max if hi else min
        readable = "tuned_readable" if "tuned_readable" in v else "recipe"
        overall = "tuned_overall" if "tuned_overall" in v else "recipe_abc"  # both chosen before the hold-out
        ints = {k: v[k] for k in INTERP if k in v}
        bi = pick(ints, key=ints.get) if ints else None
        boosted = {k: v[k] for k in ("raw_lightgbm", "raw_xgboost") if k in v}
        bb = pick(boosted, key=boosted.get)
        cells = {
            "default": v.get("default_iba"),
            "readable": v.get(readable),
            "best": v.get(overall),
            "interp": v[bi] if bi else None,
            "linear": v.get("raw_linear"),
            "boosted": v[bb],
        }
        best = pick(x for x in cells.values() if x is not None)

        def fmt(x, best=best):
            if x is None:
                return ""
            s = f"{x:.3f}"
            return f"**{s}**" if x == best else s

        spread = ""
        if roll is not None:
            r = roll[(roll.dataset == ds) & (roll.variant == readable)]
            if len(r):
                spread = f"{r['mean'].iloc[0]:.3f} ± {r['sd'].iloc[0]:.3f}"
        tag = "" if source == "E12" else " ²"
        lines.append(
            f"| {ds}{tag} | {METRIC.get(prim, prim)} | {fmt(cells['default'])} | {fmt(cells['readable'])} | "
            f"{fmt(cells['best'])} | {spread} | {fmt(cells['interp'])}{f' ({INTERP[bi]})' if bi else ''} | "
            f"{fmt(cells['linear'])} | {fmt(cells['boosted'])} ({'LightGBM' if bb == 'raw_lightgbm' else 'XGBoost'}) |"
        )
    return "\n".join(lines)


def head_to_head() -> str:
    """Readable IBA against each other model on every confirmation task: tasks won, lost, and the median gap."""
    parts = []
    for f in ("E12_confirmation_confirmation.csv", "E15_second_datasets_confirmation_confirmation.csv"):
        if (RES / f).exists():
            parts.append(pd.read_csv(RES / f))
    df = pd.concat(parts, ignore_index=True)
    df["family"] = df["variant"].str.replace(r"_s\d+$", "", regex=True)
    res = df.groupby(["dataset", "family", "primary"], as_index=False, sort=False)["value"].mean()
    others = {
        "default_iba": "IBA default",
        "raw_linear": "raw linear",
        "raw_lasso": "lasso",
        "raw_tree": "decision tree (depth 4)",
        "raw_rulefit": "RuleFit",
        "raw_symreg": "symbolic regression",
        "raw_ebm": "EBM",
        "raw_lightgbm": "raw LightGBM",
        "raw_xgboost": "raw XGBoost",
        "raw_about_linear": "linear on 'about' inputs",
    }
    rows = []
    for key, name in others.items():
        won, lost, gaps = 0, 0, []
        for _ds, g in res.groupby("dataset", sort=False):
            v = dict(zip(g.family, g.value))
            r = v.get("tuned_readable", v.get("recipe"))
            if key not in v or r is None:
                continue
            hi = g.primary.iloc[0] in HIGHER
            gap = 100 * ((r - v[key]) if hi else (v[key] - r)) / abs(v[key])  # + = IBA better
            gaps.append(gap)
            won += gap > 0
            lost += gap < 0
        if gaps:
            rows.append(f"| {name} | {len(gaps)} | {won} | {lost} | {np.median(gaps):+.1f} % |")
    head = [
        "| readable IBA against | tasks | IBA better | IBA worse | median gap (+ = IBA better) |",
        "|---|---|---|---|---|",
    ]
    return "\n".join(head + rows)


def main() -> None:
    readme = ROOT / "README.md"
    text = readme.read_text()
    a, b = "<!-- glance:start -->", "<!-- glance:end -->"
    i, j = text.index(a) + len(a), text.index(b)
    readme.write_text(text[:i] + "\n" + table() + "\n" + text[j:])
    h2h = head_to_head()
    (RES / "HEAD_TO_HEAD.md").write_text(
        "# Readable IBA, head to head (held-out data, E12 and E15)\n\n"
        "Each row compares the readable IBA model (tuned in E9-E10 for the first datasets, the fixed recipe for the "
        "second) with one other model on every confirmation task where both ran. Gap = relative difference in the "
        "task's primary metric; search set-ups are the mean over three seeds.\n\n" + h2h + "\n"
    )
    summary = RES / "SUMMARY.md"
    st = summary.read_text()
    a2, b2 = "<!-- h2h:start -->", "<!-- h2h:end -->"
    i2, j2 = st.index(a2) + len(a2), st.index(b2)
    summary.write_text(st[:i2] + "\n" + h2h + "\n" + st[j2:])
    print(table())
    print()
    print(h2h)


if __name__ == "__main__":
    main()
