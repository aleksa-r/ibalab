"""Spec for E36b, the add-on to E36 that settles the recipe's two open items on every task's E36 winner.

Open items (expansion/recipe.yaml): "x about v" outside per-class multiclass, and the link and calibration of the
model on top. Each variant changes one thing on the task's winning E36 setting (its grid setting and C) and is
compared with that winner on the same 4 development splits:

* binary and anomaly: ``about`` ("x about v" attributes added), ``temperature`` (calibration), ``log_link``
  (log link, floor 1e-6);
* multilabel: ``temperature``, ``log_link``;
* multiclass (the recipe has about, the log link and temperature on): ``no_temperature``, ``identity_link`` and
  ``floor_0.01`` (the log link bounded at log 0.01, as E24 tried).
Regression has no link or calibration here and "about" needs classes, so it has no variants.

Decision rule, written before the run: a change is adopted in the recipe for its task kinds when it lowers the
primary metric's median relative to the winner, improves at least half of the tasks and makes none more than 5 %
worse; otherwise the candidate's default stays.

    python scripts/make_expansion_addon.py RESULTS_DIR [OUT] [E36_SPEC]   # RESULTS_DIR = E36's development folder
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import yaml

ROOT = Path(__file__).resolve().parents[1]
PRIMARY = {
    "regression": "rmse",
    "binary": "log_loss",
    "anomaly": "pr_auc",
    "multiclass": "log_loss",
    "multilabel": "log_loss",
}
CHANGES = {
    "binary": {
        "about": {"iba.about": True},
        "temperature": {"estimator.calibration": "temperature"},
        "log_link": {"iba.link": "log", "iba.link_floor": 1e-6},
    },
    "multilabel": {
        "temperature": {"estimator.calibration": "temperature"},
        "log_link": {"iba.link": "log", "iba.link_floor": 1e-6},
    },
    "multiclass": {
        "no_temperature": {"estimator.calibration": "none"},
        "identity_link": {"iba.link": "identity"},
        "floor_0.01": {"iba.link_floor": 0.01},
    },
}
CHANGES["anomaly"] = CHANGES["binary"]


def winners(results: Path) -> dict[str, str]:
    """Each task's winning IBA variant: best mean primary metric over its splits, a tie to fewer literals."""
    rows = []
    for p in results.glob("*/iba.*.json"):
        j = json.loads(p.read_text())
        kind = j["config"]["task"]["kind"]
        lits = [
            s.get("n_literals") for s in j.get("splits", []) if isinstance(s, dict) and s.get("n_literals") is not None
        ]
        v = j["metrics"].get(PRIMARY[kind], np.nan)
        rows.append(
            {"id": j["id"], "kind": kind, "key": -v if kind == "anomaly" else v, "lits": np.mean(lits) if lits else 0}
        )
    df = pd.DataFrame(rows).dropna(subset=["key"])
    df["task"] = df["id"].str.split("/").str[0]
    df = df.sort_values(["task", "key", "lits"])
    return dict(zip(df.groupby("task").head(1)["task"], df.groupby("task").head(1)["id"].str.split("/", n=1).str[1]))


def main() -> None:
    results = Path(sys.argv[1])
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "experiments" / "E36b_expansion_addon.yaml"
    spec36_path = Path(sys.argv[3]) if len(sys.argv) > 3 else ROOT / "experiments" / "E36_expansion_development.yaml"
    spec36 = yaml.safe_load(spec36_path.read_text())
    win = winners(results)
    datasets = []
    for d in spec36["datasets"]:
        kind = d["task"]["kind"]
        if kind not in CHANGES:
            continue
        w = win[d["id"]]
        base = d["variants"][w]
        variants = {f"{w}.{name}": {**base, **change} for name, change in CHANGES[kind].items()}
        datasets.append({**{k: v for k, v in d.items() if k != "variants"}, "variants": variants})
    spec = {
        "name": "E36_expansion_development",  # same run root as E36, so the winners are its reference studies
        "stage": "development",
        "question": "E36b: does 'x about v', temperature calibration or the log link (binary, anomaly, multilabel), "
        "or dropping the temperature, the log link or its floor (multiclass), help each task's E36 winner? Adopted "
        "for a task kind when it lowers the median, helps at least half and costs no task over 5 %.",
        "base": spec36["base"],
        "datasets": datasets,
    }
    out.write_text(yaml.safe_dump(spec, sort_keys=False, width=120))
    print(out.name, len(datasets), "tasks,", sum(len(d["variants"]) for d in datasets), "studies")


if __name__ == "__main__":
    main()
