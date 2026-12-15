"""Spec for E34, the fixes before the expansion, on top of E31's growth (development splits, first nine tasks).

* **folds_g_cross2**: E31's growth, the comparison (records shared with E31).
* **fixes**: the same with the search scoring through the model's link (``iba.search_link``), no repeated statement
  in a group (``iba.unique_statements``) and near-ties in the grouping resolved the same way with any library
  version (``iba.stable_ties``).

    python scripts/make_fixes.py   # experiments/E34_fixes.yaml
"""

from __future__ import annotations

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
EXP = ROOT / "experiments"
BASE = {"iba": {"init": "correlation", "budget": 400}}
GROW = {"iba.add_statements": -1, "iba.add_rule": "folds", "iba.cross_groups": 2}
FIXES = {"iba.search_link": True, "iba.unique_statements": True, "iba.stable_ties": True}


def main() -> None:
    e12 = yaml.safe_load((EXP / "E12_confirmation.yaml").read_text())
    datasets = []
    for ds in e12["datasets"]:
        entry = {k: v for k, v in ds.items() if k != "variants"}
        variants = {}
        for vname, ov in ds["variants"].items():
            if vname != "tuned_readable" and not vname.startswith("tuned_readable_s"):
                continue
            sfx = vname[len("tuned_readable") :]
            variants[f"readable{sfx}"] = ov
            variants[f"folds_g_cross2{sfx}"] = {**ov, **GROW}
            variants[f"fixes{sfx}"] = {**ov, **GROW, **FIXES}
        datasets.append({**entry, "variants": variants})
    spec = {
        "name": "E34_fixes",
        "stage": "development",
        "question": "Do the three fixes (link-consistent search, unique statements, stable ties) change E31's growth? "
        "Development splits only; ETT rise is also run on both machines to check that the grouping now agrees.",
        "base": BASE,
        "datasets": datasets,
    }
    out = EXP / "E34_fixes.yaml"
    out.write_text(yaml.safe_dump(spec, sort_keys=False, width=120))
    print(out.name, sum(len(d["variants"]) for d in datasets), "studies")


if __name__ == "__main__":
    main()
