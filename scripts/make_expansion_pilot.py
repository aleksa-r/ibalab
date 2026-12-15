"""Spec for E35, the pilot on the development pool of the expansion: does every new dataset run end to end, and
how long does it take? Development splits only; no confirmation dataset is touched.

Two studies per dataset, with one fixed set of settings (nothing tuned yet):

* **readable**: rank scaling, automatic groups (hierarchical) or the data's own groups (IBA-DR panel), literal
  limit sqrt, the linear model on top, transformations chosen per group (time-based ones only for series);
* **grown**: the same with E31's growth (one statement per group, the folds stopping rule, pairs across groups).

Both carry E34's fixes (link-consistent search, no repeated statements, stable ties in the grouping).

    python scripts/make_expansion_pilot.py   # experiments/E35_expansion_pilot.yaml
"""

from __future__ import annotations

import json
import os
from pathlib import Path

import pandas as pd
import yaml

ROOT = Path(__file__).resolve().parents[1]
BASE = {"iba": {"init": "correlation", "budget": 400}}
READABLE = {
    "iba.scaler": "rank",
    "iba.max_literals": "sqrt",
    "estimator.name": "linear",
    "transforms.select": "auto",
    "iba.search": "none",
}
GROW = {"iba.add_statements": -1, "iba.add_rule": "folds", "iba.cross_groups": 2}
FIXES = {"iba.search_link": True, "iba.unique_statements": True, "iba.stable_ties": True}  # kept on after E34


def main() -> None:
    prepared = Path(os.environ.get("IBALAB_EXPANSION", "/tmp/ibcache/expansion/prepared"))
    reg = pd.read_csv(ROOT / "expansion" / "prepared.csv")
    datasets = []
    for name in reg.loc[reg["pool"] == "development", "name"]:
        m = json.loads((prepared / f"{name}.json").read_text())
        task = {"kind": m["kind"]}
        if m.get("threshold_quantile"):
            task["threshold_quantile"] = m["threshold_quantile"]
        groups = (
            {"groups.mode": "source"}
            if m.get("source_groups")
            else {"groups.mode": "auto", "groups.method": "hierarchical"}
        )
        ov = {**READABLE, **groups, **FIXES}
        if m["kind"] == "multiclass":  # one formula per class, as the tuned multiclass tasks (crop, DSADS)
            ov["iba.per_class"] = True
        datasets.append(
            {
                "id": name,
                "data": {"source": "expansion", "params": {"dataset": name}},
                "task": task,
                "variants": {"readable": ov, "grown": {**ov, **GROW}},
            }
        )
    spec = {
        "name": "E35_expansion_pilot",
        "stage": "development",
        "question": "Does every development dataset of the expansion run end to end (categorical attributes, "
        "grouped splits, image embeddings, the IBA-DR panel), and how long does each take? Fixed settings, nothing "
        "tuned; development splits only.",
        "base": BASE,
        "datasets": datasets,
    }
    out = ROOT / "experiments" / "E35_expansion_pilot.yaml"
    out.write_text(yaml.safe_dump(spec, sort_keys=False, width=120))
    print(out.name, len(datasets), "datasets,", sum(len(d["variants"]) for d in datasets), "studies")


if __name__ == "__main__":
    main()
