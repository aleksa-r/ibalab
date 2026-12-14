"""Write E18: multilabel tasks (a row can carry several labels at once), development and confirmation.

IBA handles them by binary relevance: one set of group formulas and one sigmoid per label, every label on the same
splits (stratified on how many labels a row carries). The recipe is the one fixed for E15; Yeast's 103 unnamed
features get clustered groups. Baselines are the same as in E12 and E15, also one model per label.

    python scripts/make_multilabel.py   # writes experiments/E18_multilabel(.yaml, _confirmation.yaml)
"""

from __future__ import annotations

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
DATASETS = [
    {"id": "emotions", "data": {"source": "emotions"}, "task": {"kind": "multilabel"}},
    {"id": "yeast", "data": {"source": "yeast"}, "task": {"kind": "multilabel"}},
]


def variants(ds: dict, confirmation: bool) -> dict:
    recipe = {"iba.scaler": "minmax", "iba.max_literals": "sqrt"}
    if ds["id"] == "yeast":  # one block of 103 unnamed features: groups from clustering
        recipe.update({"groups.mode": "auto", "groups.method": "varclus"})
    v = {
        "default_iba": {},
        "recipe": recipe,
        **{f"recipe_abc_s{s}": {**recipe, "iba.search": "abc", "iba.seed": s} for s in (0, 1, 2)},
        "recipe_lgbm": {**recipe, "estimator.name": "lightgbm"},
        "raw_linear": {"iba.representation": "raw"},
        "raw_lightgbm": {"iba.representation": "raw", "estimator.name": "lightgbm"},
        "raw_xgboost": {"iba.representation": "raw", "estimator.name": "xgboost"},
        "raw_lasso": {"iba.representation": "lasso"},
        **{
            f"raw_{e}": {"iba.representation": "raw", "estimator.name": e} for e in ("ebm", "tree", "rulefit", "symreg")
        },
    }
    if confirmation:
        v["raw_ebm_full"] = {"iba.representation": "raw", "estimator.name": "ebm_full"}
    return v


def main() -> None:
    question = (
        "Does IBA carry over to multilabel tasks (several labels per row) with binary relevance: one formula set "
        "and one sigmoid per label? The E15 recipe, with and without search, against raw-variable models and the "
        "established interpretable models, each also fitted per label."
    )
    for stage, suffix in (("development", ""), ("confirmation", "_confirmation")):
        datasets = [{**d, "variants": variants(d, stage == "confirmation")} for d in DATASETS]
        spec = {
            "name": f"E18_multilabel{suffix}",
            "stage": stage,
            "question": question,
            "base": {"iba": {"init": "correlation", "budget": 400}},
            "datasets": datasets,
            "reference": "default_iba",
        }
        out = ROOT / "experiments" / f"E18_multilabel{suffix}.yaml"
        out.write_text(yaml.safe_dump(spec, sort_keys=False, width=120))
        print(out, sum(len(d["variants"]) for d in datasets), "studies")


if __name__ == "__main__":
    main()
