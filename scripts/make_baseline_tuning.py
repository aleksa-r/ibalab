"""Write E19: tune the comparison models on the same development splits the IBA set-ups were tuned on.

The IBA set-ups of the first nine tasks were chosen from a large grid (E9, E10, E16), so the comparison models get a
grid too: every transformation recipe the IBA grid could use for the task (E9's ``tf`` axis), crossed with a small,
standard grid of each model's main hyperparameters. The best combination per task and model on the development
splits goes to the hold-out next to the untuned models (E12: ``raw_<model>_tuned``). EBM is not tuned: it is run
with interpret's own defaults and with a lighter setting, and one fit with the defaults takes up to 1.5 hours.

    python scripts/make_baseline_tuning.py   # writes experiments/E19_baseline_tuning.yaml
"""

from __future__ import annotations

import itertools
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
E9 = yaml.safe_load((ROOT / "experiments" / "E9_tuning.yaml").read_text())


def grids(kind: str) -> dict[str, list[dict]]:
    """Hyperparameter settings per model (dotted overrides), for a task kind."""
    clf = kind != "regression"
    out = {
        # ridge (regression) picks its penalty by internal cross-validation; logistic regression gets three
        "linear": [{"estimator.params": {"C": c}} for c in (0.1, 1.0, 10.0)] if clf else [{}],
        # lasso: LassoCV picks the penalty for regression; L1-logistic gets three strengths
        "lasso": [{"estimator.params": {"lasso_C": c}} for c in (0.01, 0.05, 0.2)] if clf else [{}],
        "tree": [
            {"estimator.params": {"max_depth": d, "min_samples_leaf": m}}
            for d, m in itertools.product((3, 4, 6), (20, 100))
        ],
        "lightgbm": [
            {"estimator.params": {"num_leaves": nl, "learning_rate": lr, "n_estimators": n}}
            for nl, lr, n in itertools.product((7, 31), (0.03, 0.1), (200, 600))
        ],
        "xgboost": [
            {"estimator.params": {"max_depth": d, "learning_rate": lr, "n_estimators": n}}
            for d, lr, n in itertools.product((3, 6), (0.03, 0.1), (200, 600))
        ],
    }
    if kind != "multiclass":
        out["rulefit"] = [{"estimator.params": {"max_rules": r}} for r in (15, 30, 60)]
        out["symreg"] = [{"estimator.params": {"parsimony_coefficient": p}} for p in (0.0005, 0.001, 0.003)]
    return out


REPRESENTATION = {"lasso": "lasso"}
ESTIMATOR = {"linear": "linear", "lasso": "linear"}


def tag(params: dict) -> str:
    short = {
        "C": "C",
        "lasso_C": "C",
        "max_depth": "d",
        "min_samples_leaf": "leaf",
        "num_leaves": "nl",
        "learning_rate": "lr",
        "n_estimators": "n",
        "max_rules": "r",
        "parsimony_coefficient": "p",
    }
    return "_".join(f"{short[k]}{v:g}" for k, v in params.items()) or "default"


def main() -> None:
    datasets = []
    for ds in E9["datasets"]:
        kind = ds["task"]["kind"]
        tf = (ds.get("grid") or {}).get("tf") or {"raw": {"transforms.default": ["raw"]}}
        variants = {}
        for model, settings in grids(kind).items():
            for setting in settings:
                for tf_name, tf_ov in tf.items():
                    params = setting.get("estimator.params", {})
                    name = f"{model}.{tag(params)}.{tf_name}"
                    variants[name] = {
                        **tf_ov,
                        "iba.representation": REPRESENTATION.get(model, "raw"),
                        "estimator.name": ESTIMATOR.get(model, model),
                        **({"estimator.params": params} if params else {}),
                    }
        entry = {k: v for k, v in ds.items() if k not in ("grid",)}
        entry["variants"] = variants
        datasets.append(entry)
    spec = {
        "name": "E19_baseline_tuning",
        "question": "Are the comparison models handicapped by fixed settings? Each is tuned on the development "
        "splits of the first nine tasks, over the same transformation recipes the IBA grid used and a small grid of "
        "its main hyperparameters; the best per task goes to the hold-out (E12, raw_<model>_tuned).",
        "base": {"iba": {"init": "correlation", "search": "none"}},
        "datasets": datasets,
    }
    out = ROOT / "experiments" / "E19_baseline_tuning.yaml"
    out.write_text(yaml.safe_dump(spec, sort_keys=False, width=120))
    print(out, sum(len(d["variants"]) for d in datasets), "studies")


if __name__ == "__main__":
    main()
