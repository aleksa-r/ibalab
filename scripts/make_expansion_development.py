"""Spec for E36, the development run of the expansion: every development task with the candidate recipe's grid and
the comparison models with their grids. Development splits only; no confirmation dataset is touched.

Tasks (42): the 22 tasks on the 16 datasets used in E0-E35 (expansion/development_existing.csv), the 14 drawn
development datasets and the 6 IBA-DR development tasks (expansion/prepared.csv, pool = development).

IBA studies follow expansion/recipe.yaml: its fixed settings and its 16 grid settings G01-G16 (scaler x literal
limit x growth x thresholds, scaler slowest); for classification each with C = 0.1, 1 and 10 of the logistic
regression on top. They are named ``iba.G07`` or ``iba.G07.C1``.

Comparison models run on the untransformed inputs with E19's grids: linear and lasso (three penalties for classes),
decision tree (6), LightGBM (8), XGBoost (8), RuleFit (3, not for multiclass) and EBM in the lighter setting of
E12 (4 bags, 10 interactions; interpret's own defaults take up to 1.5 hours a fit and are left out of the development
run). Series get three input recipes (raw; raw and differences; raw, differences and z-scores), as most tasks had in
E19; tables get the raw inputs. They are named ``<model>.<setting>.<inputs>``, e.g. ``lightgbm.nl7_lr0.03_n200.raw``.

The same generator makes E37, the selection run of the confirmation pool (``--pool confirmation``): the 66
confirmation tasks with the frozen recipe (recipe-v1: as E36, plus the log link for multilabel, E36b) and, as the
proposal's comparisons name it, the default IBA model (``default_iba``: the library's defaults, no grid choice).
Development splits only; the hold-outs are opened by E37's hold-out spec (scripts/make_confirmation_holdout.py).

    IBALAB_EXPANSION=<prepared folder> python scripts/make_expansion_development.py
    IBALAB_EXPANSION=<prepared folder> python scripts/make_expansion_development.py --pool confirmation
    python -m ibalab.experiments run experiments/E36_expansion_development.yaml --only /iba.      # the IBA grid
"""

from __future__ import annotations

import argparse
import itertools
import json
import os
from pathlib import Path

import pandas as pd
import yaml

ROOT = Path(__file__).resolve().parents[1]
BASE = {"iba": {"init": "correlation", "budget": 400}}

# the 22 tasks used in E0-E35: id, source, task, rows ordered in time (time-based transformations offered)
EXISTING = [
    ("ett_change", "ett", {"kind": "regression"}, True),
    ("ett_rise", "ett", {"kind": "binary", "threshold_quantile": 0.8}, True),
    ("ett2_change", "ett2", {"kind": "regression"}, True),
    ("ett2_rise", "ett2", {"kind": "binary", "threshold_quantile": 0.8}, True),
    ("jena_change", "jena", {"kind": "regression"}, True),
    ("jena_frost", "jena", {"kind": "binary"}, True),
    ("beijing_change", "beijing", {"kind": "regression"}, True),
    ("beijing_frost", "beijing", {"kind": "binary"}, True),
    ("appliances_change", "appliances", {"kind": "regression"}, True),
    ("appliances_spike", "appliances", {"kind": "binary", "threshold_quantile": 0.8}, True),
    ("occupancy", "occupancy", {"kind": "binary"}, True),
    ("skab", "skab", {"kind": "anomaly"}, True),
    ("smd", "smd", {"kind": "anomaly"}, True),
    ("psm", "psm", {"kind": "anomaly"}, True),
    ("crop", "crop", {"kind": "multiclass"}, False),
    ("drybean", "drybean", {"kind": "multiclass"}, False),
    ("dsads", "dsads", {"kind": "multiclass"}, False),
    ("skippd", "skippd", {"kind": "regression"}, True),
    ("stocknet_up", "stocknet", {"kind": "binary"}, True),
    ("stocknet_size", "stocknet", {"kind": "regression"}, True),
    ("emotions", "emotions", {"kind": "multilabel"}, False),
    ("yeast", "yeast", {"kind": "multilabel"}, False),
]

# expansion/recipe.yaml, `fixed`
FIXED = {
    "estimator.name": "linear",
    "transforms.select": "auto",
    "iba.tnorm": "product",
    "iba.search": "none",
    "iba.unique_statements": True,
    "iba.search_link": True,
}
OWN_GROUPS = {"groups.mode": "source"}
AUTO_GROUPS = {
    "groups.mode": "auto",
    "groups.method": "hierarchical",
    "groups.k_range": [2, 12],
    "groups.max_group_size": 8,
    "iba.stable_ties": True,
}
MULTICLASS = {
    "iba.per_class": True,
    "iba.about": True,
    "iba.link": "log",
    "iba.link_floor": 1e-6,
    "estimator.calibration": "temperature",
}
GROWTH = {"iba.add_statements": -1, "iba.add_rule": "folds", "iba.cross_groups": 2}
MULTILABEL_V1 = {"iba.link": "log", "iba.link_floor": 1e-6}  # recipe-v1 (E36b); E36 itself ran without it
IMAGES = {"embeddings.n_components": 32}

# expansion/recipe.yaml, `grid`: G01-G16 in this order (scaler slowest)
GRID = [
    {"iba.scaler": scaler, "iba.max_literals": lit, **(GROWTH if grow else {}), "iba.thresholds": thr}
    for scaler, lit, grow, thr in itertools.product(("rank", "minmax"), ("sqrt", 3), (False, True), ("off", "add"))
]
CS = (0.1, 1.0, 10.0)

SERIES_INPUTS = {
    "raw": {"transforms.default": ["raw"]},
    "raw_diff": {"transforms.default": ["raw", "diff"]},
    "raw_diff_z": {"transforms.default": ["raw", "diff", "zscore"]},
}
TABLE_INPUTS = {"raw": {"transforms.default": ["raw"]}}


def comparison_grids(kind: str) -> dict[str, list[dict]]:
    """E19's hyperparameter settings per model, plus EBM in its lighter setting."""
    clf = kind != "regression"
    out = {
        "linear": [{"C": c} for c in CS] if clf else [{}],
        "lasso": [{"lasso_C": c} for c in (0.01, 0.05, 0.2)] if clf else [{}],
        "tree": [{"max_depth": d, "min_samples_leaf": m} for d, m in itertools.product((3, 4, 6), (20, 100))],
        "lightgbm": [
            {"num_leaves": nl, "learning_rate": lr, "n_estimators": n}
            for nl, lr, n in itertools.product((7, 31), (0.03, 0.1), (200, 600))
        ],
        "xgboost": [
            {"max_depth": d, "learning_rate": lr, "n_estimators": n}
            for d, lr, n in itertools.product((3, 6), (0.03, 0.1), (200, 600))
        ],
        "ebm": [{}],
    }
    if kind != "multiclass":
        out["rulefit"] = [{"max_rules": r} for r in (15, 30, 60)]
    return out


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
    }
    return "_".join(f"{short[k]}{v:g}" for k, v in params.items()) or "default"


def variants(kind: str, groups: dict, series: bool, extra: dict, frozen: bool = False) -> dict:
    out = {}
    fixed = {**FIXED, **groups, **(MULTICLASS if kind == "multiclass" else {}), **extra}
    if frozen and kind == "multilabel":
        fixed.update(MULTILABEL_V1)
    if frozen:
        out["default_iba"] = dict(extra)
    for i, setting in enumerate(GRID, 1):
        if kind == "regression":
            out[f"iba.G{i:02d}"] = {**fixed, **setting}
        else:
            for c in CS:
                out[f"iba.G{i:02d}.C{c:g}"] = {**fixed, **setting, "estimator.params": {"C": c}}
    for model, settings in comparison_grids(kind).items():
        for params in settings:
            for inputs, ov in (SERIES_INPUTS if series else TABLE_INPUTS).items():
                out[f"{model}.{tag(params)}.{inputs}"] = {
                    **ov,
                    **extra,
                    "iba.representation": "lasso" if model == "lasso" else "raw",
                    "estimator.name": "linear" if model == "lasso" else model,
                    **({"estimator.params": params} if params else {}),
                }
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--pool", default="development", choices=["development", "confirmation"])
    pool = ap.parse_args().pool
    frozen = pool == "confirmation"
    prepared = Path(os.environ.get("IBALAB_EXPANSION", "/tmp/ibcache/expansion/prepared"))
    datasets = []
    for ds_id, source, task, series in EXISTING if not frozen else []:
        datasets.append(
            {
                "id": ds_id,
                "data": {"source": source},
                "task": task,
                "variants": variants(task["kind"], OWN_GROUPS, series, {}),
            }
        )
    reg = pd.read_csv(ROOT / "expansion" / "prepared.csv")
    for name in reg.loc[reg["pool"] == pool, "name"]:
        m = json.loads((prepared / f"{name}.json").read_text())
        task = {"kind": m["kind"]}
        if m.get("threshold_quantile"):
            task["threshold_quantile"] = m["threshold_quantile"]
        datasets.append(
            {
                "id": name,
                "data": {"source": "expansion", "params": {"dataset": name}},
                "task": task,
                "variants": variants(
                    m["kind"],
                    OWN_GROUPS if m.get("source_groups") else AUTO_GROUPS,
                    bool(m["time_series"] and m.get("time_features", True)),
                    IMAGES if m.get("embedding") else {},
                    frozen,
                ),
            }
        )
    if frozen:
        spec = {
            "name": "E37_confirmation_selection",
            "stage": "development",
            "question": "E37, the confirmation pool's selection run: each of the 66 confirmation tasks chooses its "
            "setting from the frozen recipe's 16 (recipe-v1, with C for classification) and each comparison model "
            "its setting from its grid, on the task's own development splits. Hold-outs stay closed here.",
            "base": BASE,
            "datasets": datasets,
        }
        out = ROOT / "experiments" / "E37_confirmation_selection.yaml"
    else:
        spec = {
            "name": "E36_expansion_development",
            "stage": "development",
            "question": "Which of the candidate recipe's 16 settings (scaling x literal limit x growth x thresholds, "
            "with C for classification) does each development task choose on its own development splits, and how do "
            "the comparison models do when tuned the same way? All 42 development tasks; development splits only.",
            "base": BASE,
            "datasets": datasets,
        }
        out = ROOT / "experiments" / "E36_expansion_development.yaml"
    out.write_text(yaml.safe_dump(spec, sort_keys=False, width=120))
    n_iba = sum(sum(v.startswith("iba.") for v in d["variants"]) for d in datasets)
    n_all = sum(len(d["variants"]) for d in datasets)
    print(
        out.name, len(datasets), "tasks,", n_iba, "IBA studies,", n_all - n_iba, "comparison studies,", n_all, "in all"
    )


if __name__ == "__main__":
    main()
