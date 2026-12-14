"""Write the README's "Results at a glance" table from the result files, so the README cannot drift from them.

Held-out (confirmation) numbers of E12 (tuned set-ups, first datasets), E15 (fixed recipe, second datasets),
E11 (StockNet, with its baselines) and E18 (multilabel), with the spread over three rolling windows (E13) for the
readable IBA model. Search set-ups are the mean over their three seeds. Replaces the text between the markers
<!-- glance:start --> and <!-- glance:end -->.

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
INTERP = {
    "raw_lasso": "lasso",
    "raw_ebm": "EBM",
    "raw_ebm_full": "EBM full",
    "raw_tree": "tree",
    "raw_rulefit": "RuleFit",
    "raw_symreg": "SR",
}
# confirmation result files; StockNet's IBA set-ups come from E11 (search on both embeddings = the readable set-up
# chosen in development, no search = its default) and its baselines from the E11 baselines run
SOURCES = [
    ("E12", ["E12_confirmation_confirmation.csv"], {}),
    ("E15", ["E15_second_datasets_confirmation_confirmation.csv"], {}),
    (
        "E11",
        ["E11_stocknet_confirmation.csv", "E11_stocknet_baselines_confirmation.csv"],
        {
            "both_prototypes_abc": "tuned_readable",
            "both_prototypes": "default_iba",
            "raw_linear_all": "raw_linear",
            "raw_lightgbm_all": "raw_lightgbm",
        },
    ),
    ("E18", ["E18_multilabel_confirmation_confirmation.csv"], {}),
]
TAG = {"E12": "", "E15": " ²", "E11": " ³", "E18": " ⁴"}


def results() -> pd.DataFrame:
    """One row per (source, task, set-up family): search set-ups are averaged over their seeds."""
    parts = []
    for source, files, rename in SOURCES:
        for f in files:
            if (RES / f).exists():
                d = pd.read_csv(RES / f).assign(source=source)
                d["family"] = d["variant"].str.replace(r"_s\d+$", "", regex=True).replace(rename)
                parts.append(d)
    df = pd.concat(parts, ignore_index=True)
    return df.groupby(["source", "dataset", "family", "primary"], as_index=False, sort=False)["value"].mean()


def table() -> str:
    res = results()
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
        # both chosen before the hold-out; StockNet's readable set-up is also its best development set-up
        overall = next((k for k in ("tuned_overall", "recipe_abc", "tuned_readable") if k in v), None)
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
            s = f"{x:.3f}" if abs(x) >= 0.1 else f"{x:.4g}"
            return f"**{s}**" if x == best else s

        spread = ""
        if roll is not None:
            r = roll[(roll.dataset == ds) & (roll.variant == readable)]
            if len(r):
                spread = f"{r['mean'].iloc[0]:.3f} ± {r['sd'].iloc[0]:.3f}"
        tag = TAG[source]
        lines.append(
            f"| {ds}{tag} | {METRIC.get(prim, prim)} | {fmt(cells['default'])} | {fmt(cells['readable'])} | "
            f"{fmt(cells['best'])} | {spread} | {fmt(cells['interp'])}{f' ({INTERP[bi]})' if bi else ''} | "
            f"{fmt(cells['linear'])} | {fmt(cells['boosted'])} ({'LightGBM' if bb == 'raw_lightgbm' else 'XGBoost'}) |"
        )
    return "\n".join(lines)


def head_to_head() -> str:
    """Readable IBA against each other model on every confirmation task: tasks won, lost, and the median gap."""
    res = results()
    others = {
        "default_iba": "IBA default",
        "raw_linear": "raw linear",
        "raw_lasso": "lasso",
        "raw_tree": "decision tree (depth 4)",
        "raw_rulefit": "RuleFit",
        "raw_symreg": "symbolic regression",
        "raw_ebm": "EBM (light settings)",
        "raw_ebm_full": "EBM (interpret defaults)",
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


def interp_table() -> str:
    """Median size, stability and faithfulness per model, from E17 (development splits)."""
    f = RES / "E17_interpretability.csv"
    if not f.exists():
        return ""
    df = pd.read_csv(f)
    names = {
        "iba_readable": ("IBA readable", "literals"),
        "raw_lasso": ("lasso", "inputs"),
        "raw_tree": ("decision tree (depth 4)", "leaves"),
        "raw_rulefit": ("RuleFit", "rules and terms"),
        "raw_symreg": ("symbolic regression", "nodes"),
    }
    lines = [
        "| model | tasks | median size | stability of the explanation | stability of the inputs | faithfulness |",
        "|---|---|---|---|---|---|",
    ]
    for m, (name, unit) in names.items():
        g = df[df.model == m]
        if g.empty:
            continue
        faith = g["faithfulness"].median()
        lines.append(
            f"| {name} | {g.task.nunique()} | {g['size'].median():.0f} {unit} | {g.stability_splits.median():.2f} | "
            f"{g.stability_inputs.median():.2f} | {'' if np.isnan(faith) else f'{faith:.2f}'} |"
        )
    return "\n".join(lines)


def main() -> None:
    readme = ROOT / "README.md"
    text = readme.read_text()
    a, b = "<!-- glance:start -->", "<!-- glance:end -->"
    i, j = text.index(a) + len(a), text.index(b)
    text = text[:i] + "\n" + table() + "\n" + text[j:]
    it = interp_table()
    if it and "<!-- interp:start -->" in text:
        i, j = text.index("<!-- interp:start -->") + len("<!-- interp:start -->"), text.index("<!-- interp:end -->")
        text = text[:i] + "\n" + it + "\n" + text[j:]
    readme.write_text(text)
    if it:  # the same table in SUMMARY.md
        sm = RES / "SUMMARY.md"
        st = sm.read_text()
        if "<!-- interp:start -->" in st:
            i, j = st.index("<!-- interp:start -->") + len("<!-- interp:start -->"), st.index("<!-- interp:end -->")
            sm.write_text(st[:i] + "\n" + it + "\n" + st[j:])
    h2h = head_to_head()
    (RES / "HEAD_TO_HEAD.md").write_text(
        "# Readable IBA, head to head (held-out data: E12, E15, E11, E18)\n\n"
        "Each row compares the readable IBA model (tuned in E9-E10 for the first datasets, chosen in E11 development "
        "for StockNet, the fixed recipe for the second datasets and the multilabel tasks) with one other model on "
        "every confirmation task where both ran. Gap = relative difference in the "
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
