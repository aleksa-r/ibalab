"""Write the README's result tables from the result files, so the README cannot drift from them.

Held-out (confirmation) numbers of E12 (tuned set-ups, first datasets), E15 (fixed recipe, second datasets),
E11 (StockNet, with its baselines) and E18 (multilabel), with the spread over three rolling windows (E13) for the
readable IBA model. Search set-ups are the mean over their three seeds. On the first nine tasks the comparison
models are the ones tuned in development (E19, ``raw_<model>_tuned``); EBM keeps its two fixed settings.
Fills the blocks ``glance``, ``h2h`` and ``interp`` of README.md and README.sr.md, and writes
docs/results/HEAD_TO_HEAD.md.

    python scripts/results_glance.py
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
from readme_blocks import fill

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


def results(tuned: bool = True) -> pd.DataFrame:
    """One row per (source, task, set-up family): search set-ups are averaged over their seeds. With ``tuned``, a
    comparison model tuned in development (``raw_<model>_tuned``) stands in for its untuned version."""
    parts = []
    for source, files, rename in SOURCES:
        for f in files:
            if (RES / f).exists():
                d = pd.read_csv(RES / f).assign(source=source)
                d["family"] = d["variant"].str.replace(r"_s\d+$", "", regex=True).replace(rename)
                parts.append(d)
    df = pd.concat(parts, ignore_index=True)
    out = df.groupby(["source", "dataset", "family", "primary"], as_index=False, sort=False)["value"].mean()
    is_tuned = out.family.str.endswith("_tuned")
    if not tuned:
        return out[~is_tuned]
    has = set(zip(out.dataset[is_tuned], out.family[is_tuned].str.replace("_tuned", "", regex=False)))
    out = out[~np.array([(d, f) in has for d, f in zip(out.dataset, out.family)], dtype=bool)].copy()
    out["family"] = out.family.str.replace("_tuned", "", regex=False)
    return out


HEAD = {
    "en": "| task | metric | IBA default | IBA readable | IBA overall | readable, 3 windows "
    "| best other interpretable ¹ | raw linear | raw boosted ¹ |",
    "sr": "| zadatak | metrika | IBA podrazumevani | IBA čitljivi | IBA najbolji | čitljivi, 3 prozora "
    "| najbolji drugi interpretabilni ¹ | linearni | boosting ¹ |",
}
METRIC_SR = {"log_loss": "log-gubitak ↓", "rmse": "RMSE ↓", "pr_auc": "PR-AUC ↑"}


def _num(x: float, lang: str) -> str:
    s = f"{x:.3f}" if abs(x) >= 0.1 else f"{x:.4g}"
    return s.replace(".", ",") if lang == "sr" else s


INTERP_SR = {"lasso": "laso", "EBM full": "EBM podrazumevani", "tree": "stablo"}


def _label(key: str, lang: str) -> str:
    name = INTERP[key]
    return INTERP_SR.get(name, name) if lang == "sr" else name


def table(lang: str = "en") -> str:
    res = results()
    roll = pd.read_csv(RES / "E13_rolling_summary.csv") if (RES / "E13_rolling_summary.csv").exists() else None
    lines = [HEAD[lang], "|---|---|---|---|---|---|---|---|---|"]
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
            return f"**{_num(x, lang)}**" if x == best else _num(x, lang)

        spread = ""
        if roll is not None:
            r = roll[(roll.dataset == ds) & (roll.variant == readable)]
            if len(r):
                mean, sd = r["mean"].iloc[0], r["sd"].iloc[0]
                d = 3 if abs(mean) >= 0.1 else max(3, 3 - int(np.floor(np.log10(abs(mean)))))  # sd as precise as mean
                spread = f"{mean:.{d}f} ± {sd:.{d}f}"
                spread = spread.replace(".", ",") if lang == "sr" else spread
        metric = METRIC.get(prim, prim) if lang == "en" else METRIC_SR.get(prim, prim)
        lines.append(
            f"| {ds}{TAG[source]} | {metric} | {fmt(cells['default'])} | {fmt(cells['readable'])} | "
            f"{fmt(cells['best'])} | {spread} | {fmt(cells['interp'])}{f' ({_label(bi, lang)})' if bi else ''} | "
            f"{fmt(cells['linear'])} | {fmt(cells['boosted'])} ({'LightGBM' if bb == 'raw_lightgbm' else 'XGBoost'}) |"
        )
    return "\n".join(lines)


OTHERS = {
    "default_iba": ("IBA default", "IBA podrazumevani"),
    "raw_linear": ("raw linear", "linearni model"),
    "raw_lasso": ("lasso", "laso"),
    "raw_tree": ("decision tree", "stablo odlučivanja"),
    "raw_rulefit": ("RuleFit", "RuleFit"),
    "raw_symreg": ("symbolic regression", "simbolička regresija"),
    "raw_ebm": ("EBM (light settings)", "EBM (lakša podešavanja)"),
    "raw_ebm_full": ("EBM (interpret defaults)", "EBM (podrazumevana podešavanja)"),
    "raw_lightgbm": ("raw LightGBM", "LightGBM"),
    "raw_xgboost": ("raw XGBoost", "XGBoost"),
    "raw_about_linear": ("linear on 'about' inputs", "linearni model na atributima „oko“"),
}


def _left(v: dict, side: str):
    """The IBA set-up on the left of a comparison: the readable one, or the best development set-up overall."""
    if side == "overall":
        return next((v[k] for k in ("tuned_overall", "recipe_abc", "tuned_readable") if k in v), None)
    return v.get("tuned_readable", v.get("recipe"))


def gap_of(r: float, other: float, primary: str) -> float:
    """Relative difference in the primary metric, + = the IBA set-up is better."""
    hi = primary in HIGHER
    return 100 * ((r - other) if hi else (other - r)) / abs(other)


def head_to_head(lang: str = "en", tuned: bool = True, side: str = "readable", tasks=None) -> str:
    """An IBA set-up against each other model on every confirmation task: tasks won, lost, and the median gap."""
    res = results(tuned)
    if tasks is not None:
        res = res[res.dataset.isin(tasks)]
    rows = []
    for key, names in OTHERS.items():
        if side == "overall" and key == "default_iba":
            continue
        won, lost, gaps = 0, 0, []
        for _ds, g in res.groupby("dataset", sort=False):
            v = dict(zip(g.family, g.value))
            r = _left(v, side)
            if key not in v or r is None:
                continue
            gap = gap_of(r, v[key], g.primary.iloc[0])
            gaps.append(gap)
            won += gap > 0
            lost += gap < 0
        if gaps:
            m = float(np.median(gaps))
            med = "0.0 %" if abs(m) < 0.05 else f"{m:+.1f} %"
            rows.append(
                f"| {names[0 if lang == 'en' else 1]} | {len(gaps)} | {won} | {lost} | "
                f"{med if lang == 'en' else med.replace('.', ',')} |"
            )
    who = {"readable": ("readable IBA", "čitljivi IBA"), "overall": ("IBA overall", "IBA najbolji")}[side]
    head = {
        "en": f"| {who[0]} against | tasks | IBA better | IBA worse | median gap (+ = IBA better) |",
        "sr": f"| {who[1]} protiv | zadataka | IBA bolji | IBA lošiji | medijana razlike (+ = IBA bolji) |",
    }[lang]
    return "\n".join([head, "|---|---|---|---|---|"] + rows)


KIND = {
    "regression": [
        "ett_change",
        "jena_change",
        "skippd",
        "appliances_change",
        "beijing_change",
        "ett2_change",
        "stocknet_size",
    ],
    "binary or anomaly": [
        "ett_rise",
        "jena_frost",
        "occupancy",
        "skab",
        "appliances_spike",
        "beijing_frost",
        "ett2_rise",
        "smd",
        "psm",
        "stocknet_up",
    ],
    "multiclass": ["crop", "dsads", "drybean"],
    "multilabel": ["emotions", "yeast"],
}


def by_kind() -> str:
    """Readable IBA against the linear model, lasso, the better boosted model and the best other interpretable model,
    per kind of task."""
    res = results()
    lines = [
        "| kind of task | tasks | vs linear | vs lasso | vs best boosted | vs best other interpretable |",
        "|---|---|---|---|---|---|",
    ]
    for kind, tasks in KIND.items():
        cells = {"linear": [], "lasso": [], "boosted": [], "interp": []}
        for _ds, g in res[res.dataset.isin(tasks)].groupby("dataset", sort=False):
            v, prim = dict(zip(g.family, g.value)), g.primary.iloc[0]
            r = _left(v, "readable")
            pick = max if prim in HIGHER else min
            others = {
                "linear": v.get("raw_linear"),
                "lasso": v.get("raw_lasso"),
                "boosted": pick([v[k] for k in ("raw_lightgbm", "raw_xgboost") if k in v], default=None),
                "interp": pick([v[k] for k in INTERP if k in v], default=None),
            }
            for k, o in others.items():
                if o is not None and r is not None:
                    cells[k].append(gap_of(r, o, prim))

        def cell(g):
            return f"{sum(x > 0 for x in g)} of {len(g)}, {np.median(g):+.1f} %" if g else ""

        n = len(res[res.dataset.isin(tasks)].dataset.unique())
        lines.append(f"| {kind} | {n} | " + " | ".join(cell(cells[k]) for k in cells) + " |")
    return "\n".join(lines)


SHORT_NAMES = {
    "default_iba": "default",
    "raw_linear": "linear",
    "raw_lasso": "lasso",
    "raw_tree": "tree",
    "raw_rulefit": "RuleFit",
    "raw_symreg": "SR",
    "raw_ebm": "EBM",
    "raw_ebm_full": "EBM full",
    "raw_lightgbm": "LightGBM",
    "raw_xgboost": "XGBoost",
}


def per_task() -> str:
    """Gap of readable IBA to every other model, task by task (+ = IBA better, in %)."""
    res = results()
    lines = ["| task | " + " | ".join(SHORT_NAMES.values()) + " |", "|---" * (len(SHORT_NAMES) + 1) + "|"]
    for (source, ds), g in res.groupby(["source", "dataset"], sort=False):
        v, prim = dict(zip(g.family, g.value)), g.primary.iloc[0]
        r = _left(v, "readable")
        cells = [f"{gap_of(r, v[k], prim):+.1f}" if k in v and r is not None else "" for k in SHORT_NAMES]
        lines.append(f"| {ds}{TAG[source]} | " + " | ".join(cells) + " |")
    return "\n".join(lines)


def paired_table() -> str:
    """Counts of paired moving-block bootstrap tests (95 %) of readable IBA against each model, from
    ``scripts/pairwise_tests.py``; only tasks scored by a per-row loss (squared error or log loss)."""
    f = RES / "pairwise_tests.csv"
    if not f.exists():
        return ""
    d = pd.read_csv(f)
    lines = [
        "| readable IBA against | tasks tested | IBA clearly better | no clear difference | IBA clearly worse |",
        "|---|---|---|---|---|",
    ]
    for key, names in OTHERS.items():
        g = d[d.model == key]
        if g.empty:
            continue
        better, worse = int((g.ci_high < 0).sum()), int((g.ci_low > 0).sum())
        lines.append(f"| {names[0]} | {len(g)} | {better} | {len(g) - better - worse} | {worse} |")
    return "\n".join(lines)


def interp_table(lang: str = "en") -> str:
    """Median size, stability and faithfulness per model, from E17 (development splits)."""
    f = RES / "E17_interpretability.csv"
    if not f.exists():
        return ""
    df = pd.read_csv(f)
    # each comparison model as it was confirmed: tuned (E19) on the first nine tasks, standard settings elsewhere
    tuned = df[df.model.str.endswith("_tuned")]
    has = set(zip(tuned.task, tuned.model.str.replace("_tuned", "", regex=False)))
    df = df[[(t, m) not in has for t, m in zip(df.task, df.model)]].copy()
    df["model"] = df.model.str.replace("_tuned", "", regex=False)
    names = {
        "iba_readable": (("IBA readable", "literals"), ("IBA čitljivi", "literala")),
        "raw_lasso": (("lasso", "inputs"), ("laso", "ulaza")),
        "raw_tree": (("decision tree", "leaves"), ("stablo odlučivanja", "listova")),
        "raw_rulefit": (("RuleFit", "rules and terms"), ("RuleFit", "pravila i članova")),
        "raw_symreg": (("symbolic regression", "nodes"), ("simbolička regresija", "čvorova")),
    }
    head = {
        "en": "| model | tasks | median size | stability of the explanation | stability of the inputs | faithfulness |",
        "sr": "| model | zadataka | medijana veličine | stabilnost objašnjenja | stabilnost ulaza | vernost |",
    }[lang]
    lines = [head, "|---|---|---|---|---|---|"]
    for m, pair in names.items():
        name, unit = pair[0 if lang == "en" else 1]
        g = df[df.model == m]
        if g.empty:
            continue
        faith = g["faithfulness"].median()
        cells = [
            f"{g['size'].median():.0f} {unit}",
            f"{g.stability_splits.median():.2f}",
            f"{g.stability_inputs.median():.2f}",
            "" if np.isnan(faith) else f"{faith:.2f}",
        ]
        if lang == "sr":
            cells = [c.replace(".", ",") for c in cells]
        lines.append(f"| {name} | {g.task.nunique()} | " + " | ".join(cells) + " |")
    return "\n".join(lines)


def main() -> None:
    fill("glance", {lang: table(lang) for lang in ("en", "sr")})
    fill("h2h", {lang: head_to_head(lang) for lang in ("en", "sr")})
    it = {lang: interp_table(lang) for lang in ("en", "sr")}
    if it["en"]:
        fill("interp", it)
    tuned_tasks = sorted(results().query("source == 'E12'").dataset.unique())
    (RES / "HEAD_TO_HEAD.md").write_text(
        "# IBA, head to head (held-out data: E12, E15, E11, E18)\n\n"
        "Each table compares an IBA set-up with the other models on every confirmation task where both ran. The "
        "readable IBA model is the set-up tuned in development for the first nine tasks (E9, E10, E16, E20), the one "
        "chosen in E11 development for StockNet, and the fixed recipe for the second datasets and the multilabel "
        "tasks. Gap = relative difference in the task's primary metric, + = IBA better; search set-ups are the mean "
        "over three seeds. On the first nine tasks the comparison models are the versions tuned on the same "
        "development splits (E19); elsewhere they keep their standard settings, as the IBA recipe does.\n\n"
        "## 1. Readable IBA against each model\n\n" + head_to_head() + "\n\n"
        "## 2. The best IBA set-up of any kind against each model\n\n"
        "IBA overall is the best development set-up without the readability constraint (it may use one variable per "
        "group or a boosted model on top).\n\n" + head_to_head(side="overall") + "\n\n"
        "## 3. Readable IBA by kind of task\n\n"
        "Tasks won and median gap against the linear model, lasso, the better of LightGBM and XGBoost, and the best of "
        "the other interpretable models (the last two are picked on the hold-out, so they are flattered).\n\n"
        + by_kind()
        + "\n\n"
        "## 4. Only the tuned tasks, and only the fixed recipe\n\n"
        "The first nine tasks, where IBA and the comparison models were both tuned on the same splits:\n\n"
        + head_to_head(tasks=tuned_tasks)
        + "\n\n"
        f"The other {len(set(results().dataset) - set(tuned_tasks))} tasks, where IBA used one recipe fixed in "
        "advance (StockNet: its own development choice) and the comparison models their standard settings:\n\n"
        + head_to_head(tasks=sorted(set(results().dataset) - set(tuned_tasks)))
        + "\n\n"
        "## 5. Is the difference clear? Paired tests\n\n"
        "Moving-block bootstrap 95 % interval of the mean per-row loss difference (squared error or log loss) on "
        "identical test rows. Tasks scored by PR-AUC (SKAB, SMD, PSM) and rows copied without per-row losses are left "
        "out. Clearly better = the whole interval below zero.\n\n" + paired_table() + "\n\n"
        "## 6. Task by task\n\n"
        "Gap of readable IBA to each model, in % (+ = IBA better).\n\n" + per_task() + "\n\n"
        "## 7. Against the untuned comparison models\n\n"
        "Standard settings everywhere (depth-4 tree, 30 RuleFit rules, library defaults of the boosted models).\n\n"
        + head_to_head(tuned=False)
        + "\n"
    )
    print(table())
    print()
    print(head_to_head())


if __name__ == "__main__":
    main()
