"""Write E15: the round-2 recipe, fixed in advance from what E9-E16 taught, on a second dataset per domain.

Nothing is tuned on these datasets: the recipe is decided before they are seen, so the development and the
confirmation runs test whether the lessons carry over.

    python scripts/make_second_datasets.py   # writes experiments/E15_second_datasets(.yaml, _confirmation.yaml)
"""

from __future__ import annotations

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]

DATASETS = [
    {"id": "ett2_change", "data": {"source": "ett2"}, "task": {"kind": "regression"}, "tf": ["raw", "diff"]},
    {
        "id": "ett2_rise",
        "data": {"source": "ett2"},
        "task": {"kind": "binary", "threshold_quantile": 0.8},
        "tf": ["raw", "diff"],
    },
    {"id": "beijing_change", "data": {"source": "beijing"}, "task": {"kind": "regression"}, "tf": ["raw", "diff"]},
    {"id": "beijing_frost", "data": {"source": "beijing"}, "task": {"kind": "binary"}, "tf": ["raw"]},
    {"id": "smd", "data": {"source": "smd"}, "task": {"kind": "anomaly"}, "tf": ["raw", "rolling_std"]},
    {"id": "psm", "data": {"source": "psm"}, "task": {"kind": "anomaly"}, "tf": ["raw", "rolling_std"]},
    {"id": "appliances_change", "data": {"source": "appliances"}, "task": {"kind": "regression"}, "tf": ["raw"]},
    {
        "id": "appliances_spike",
        "data": {"source": "appliances"},
        "task": {"kind": "binary", "threshold_quantile": 0.8},
        "tf": ["raw"],
    },
    {"id": "drybean", "data": {"source": "drybean"}, "task": {"kind": "multiclass"}, "tf": ["raw"]},
]


def variants(ds: dict, confirmation: bool = False) -> dict:
    kind, tf = ds["task"]["kind"], ds["tf"]
    recipe = {"iba.scaler": "minmax", "iba.max_literals": "sqrt", "transforms.select": "auto"}
    if kind == "multiclass":
        recipe.update({"iba.per_class": True, "iba.about": True, "iba.link": "log"})
        recipe.pop("transforms.select")
    if ds["id"] in ("smd", "psm"):  # one block of unnamed server metrics: let the groups come from clustering
        recipe.update({"groups.mode": "auto", "groups.method": "varclus"})
    base_tf = {"transforms.default": tf}
    v = {
        "default_iba": {**base_tf, "iba.per_class": kind == "multiclass"},
        "recipe": {**base_tf, **recipe},
        **{f"recipe_abc_s{s}": {**base_tf, **recipe, "iba.search": "abc", "iba.seed": s} for s in (0, 1, 2)},
        "recipe_lgbm": {**base_tf, **recipe, "estimator.name": "lightgbm"},
        "raw_linear": {**base_tf, "iba.representation": "raw"},
        "raw_lightgbm": {**base_tf, "iba.representation": "raw", "estimator.name": "lightgbm"},
        "raw_xgboost": {**base_tf, "iba.representation": "raw", "estimator.name": "xgboost"},
        "raw_lasso": {**base_tf, "iba.representation": "lasso"},
    }
    for est in ("ebm", "tree") + (() if kind == "multiclass" else ("rulefit", "symreg")):
        v[f"raw_{est}"] = {**base_tf, "iba.representation": "raw", "estimator.name": est}
    if confirmation:  # interpret's full defaults: up to an hour a fit, so on the hold-out only
        v["raw_ebm_full"] = {**base_tf, "iba.representation": "raw", "estimator.name": "ebm_full"}
    if kind == "multiclass":
        v["raw_about_linear"] = {**base_tf, "iba.representation": "raw_about"}
    return v


def main() -> None:
    datasets = [{"id": d["id"], "data": d["data"], "task": d["task"], "variants": variants(d)} for d in DATASETS]
    question = (
        "Do the round-2 lessons carry over to datasets that played no part in choosing them? One recipe fixed in "
        "advance (min-max predicates, literal limit sqrt of the group size, transformations chosen per group; "
        "per-class formulas with 'about' predicates and the log link for multiclass; clustered groups for the "
        "server metrics), with and without the bee-colony search, against raw-variable models and established "
        "interpretable models."
    )
    for stage, suffix in (("development", ""), ("confirmation", "_confirmation")):
        datasets = [
            {"id": d["id"], "data": d["data"], "task": d["task"], "variants": variants(d, stage == "confirmation")}
            for d in DATASETS
        ]
        spec = {
            "name": f"E15_second_datasets{suffix}",
            "stage": stage,
            "question": question,
            "base": {"iba": {"init": "correlation", "budget": 400}},
            "datasets": datasets,
            "reference": "default_iba",
            "show_formulas": ["recipe", "recipe_abc_s0"],
        }
        out = ROOT / "experiments" / f"E15_second_datasets{suffix}.yaml"
        out.write_text(yaml.safe_dump(spec, sort_keys=False, width=120))
        print(out, sum(len(d["variants"]) for d in datasets), "studies")


if __name__ == "__main__":
    main()
