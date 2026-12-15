"""E21: PSM tuned. Added after the fixed recipe failed on PSM's hold-out (E15), to ask whether tuning on PSM's own
development splits would have changed that. IBA and the comparison models are tuned on the same splits, as on the
first nine tasks (E9, E19), and the chosen set-ups are run once on the hold-out.

    python scripts/make_psm_tuning.py development     # writes experiments/E21_psm_tuning.yaml (the grid)
    python scripts/make_psm_tuning.py confirmation docs/results/E21_psm_tuning_development.csv
                                                      # writes experiments/E21_psm_tuning_confirmation.yaml
"""

from __future__ import annotations

import itertools
import sys
from pathlib import Path

import pandas as pd
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_baseline_tuning import ESTIMATOR, REPRESENTATION, grids, tag  # noqa: E402

# the grid has no search: on the tuned tasks a search rarely beat the set-up without one (E10, E20)

ROOT = Path(__file__).resolve().parents[1]
DATA = {"id": "psm", "data": {"source": "psm"}, "task": {"kind": "anomaly"}}
TF = {"raw": ["raw"], "rstd": ["raw", "rolling_std"]}
GROUPS = {
    "hier": {"groups.mode": "auto", "groups.method": "hierarchical"},
    "varclus": {"groups.mode": "auto", "groups.method": "varclus"},
    "kmeans": {"groups.mode": "auto", "groups.method": "kmeans"},
    "single": {"groups.mode": "none"},  # one variable per group
}
LITERALS = {"L2": 2, "L3": 3, "sqrt": "sqrt"}
MODELS = {"linear": "linear", "lgbm": "lightgbm"}


def development() -> dict:
    variants = {}
    for sc, (gn, g), (ln, lit), (mn, m), (tn, tf) in itertools.product(
        ("minmax", "rank"), GROUPS.items(), LITERALS.items(), MODELS.items(), TF.items()
    ):
        variants[f"iba.{sc}.{gn}.{ln}.{mn}.{tn}"] = {
            "iba.scaler": sc,
            **g,
            "iba.max_literals": lit,
            "estimator.name": m,
            "transforms.default": tf,
        }
    for model, settings in grids("anomaly").items():
        for setting, (tn, tf) in itertools.product(settings, TF.items()):
            params = setting.get("estimator.params", {})
            variants[f"{model}.{tag(params)}.{tn}"] = {
                "transforms.default": tf,
                "iba.representation": REPRESENTATION.get(model, "raw"),
                "estimator.name": ESTIMATOR.get(model, model),
                **({"estimator.params": params} if params else {}),
            }
    return {
        "name": "E21_psm_tuning",
        "stage": "development",
        "question": "PSM tuned (added after the fixed recipe failed on its hold-out): IBA set-ups (scaling x "
        "grouping x literal limit x model on top x transformations) and the comparison models' main "
        "hyperparameters, on the same development splits.",
        "base": {"iba": {"init": "correlation", "budget": 400}},
        "datasets": [{**DATA, "variants": variants}],
        "reference": "iba.minmax.varclus.sqrt.linear.rstd",
    }


def confirmation(csv: str) -> dict:
    dev = development()["datasets"][0]["variants"]
    res = pd.read_csv(csv)
    best = res.sort_values("value", ascending=False).drop_duplicates("variant")  # PR-AUC: higher is better
    iba = best[best.variant.str.startswith("iba.")]
    readable = iba[iba.variant.str.contains(".linear.") & ~iba.variant.str.contains(".single.")].iloc[0].variant
    overall = iba.iloc[0].variant
    variants = {
        "tuned_readable": dev[readable],
        "tuned_overall": dev[overall],
    }
    # the model on top tuned with the comparison models' grids (E23), on the same development splits
    from make_confirmation import RETUNE_KEYS, retuned

    for label, fam in (("tuned_readable", "readable"), ("tuned_overall", "overall")):
        extra = retuned().get(("psm", fam), {}).get("", {})
        variants[label] = {**variants[label], **{k: v for k, v in extra.items() if k in RETUNE_KEYS}}
    for model in ("linear", "lasso", "tree", "lightgbm", "xgboost", "rulefit", "symreg"):
        top = best[best.variant.str.startswith(model + ".")].iloc[0].variant
        variants[f"raw_{model}_tuned"] = dev[top]
    return {
        "name": "E21_psm_tuning_confirmation",
        "stage": "confirmation",
        "question": "PSM tuned: the set-ups chosen on PSM's development splits, run once on the hold-out.",
        "chosen_in_development": {"tuned_readable": readable, "tuned_overall": overall},
        "base": {"iba": {"init": "correlation", "budget": 400}},
        "datasets": [{**DATA, "variants": variants}],
        "reference": "tuned_readable",
        "show_formulas": ["tuned_readable"],
    }


def main() -> None:
    stage = sys.argv[1]
    spec = development() if stage == "development" else confirmation(sys.argv[2])
    out = ROOT / "experiments" / f"{spec['name']}.yaml"
    out.write_text(yaml.safe_dump(spec, sort_keys=False, width=120))
    print(out, len(spec["datasets"][0]["variants"]), "studies")


if __name__ == "__main__":
    main()
