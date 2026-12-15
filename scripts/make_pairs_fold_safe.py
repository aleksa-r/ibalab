"""Specs for E32 (statements combined across groups) and E33 (cut points chosen inside each inner fold).

E32, on E12's confirmed readable set-ups of the first nine tasks, development splits:
* **folds_g_cross2**: E31's growth (every inner fold must improve; at most one statement per group; literal pairs
  across groups), the comparison (records shared with E31).
* **pairs**: the same growth whose candidates also combine two of the formula's own statements: "A AND B" and
  "A AND NOT B", where NOT B is the negation of B's whole conjunction (``iba.statement_pairs``).

E33, same set-ups, "x above t" added next to "x high" (``iba.thresholds: add``, as in E29's thr_add):
* **thr_add_fs**: the cut points are chosen again inside each inner fold that scores formulas (``iba.fold_safe``);
  thr_add (E29) is the comparison.
* **thr_add_grow / thr_add_grow_fs**: the same with E31's growth, without and with fold-safe cut points (the growth
  scores candidates on the inner folds too).

    python scripts/make_pairs_fold_safe.py   # experiments/E32_statement_pairs.yaml, E33_fold_safe.yaml
"""

from __future__ import annotations

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
EXP = ROOT / "experiments"
BASE = {"iba": {"init": "correlation", "budget": 400}}
GROW = {"iba.add_statements": -1, "iba.add_rule": "folds", "iba.cross_groups": 2}
SPECS = {
    "E32_statement_pairs": (
        {"folds_g_cross2": GROW, "pairs": {**GROW, "iba.statement_pairs": True}},
        "Do grown statements that combine two of the formula's own statements ('A AND B', 'A AND NOT B') help beyond "
        "E31's growth? Development splits only; E31's folds_g_cross2 is the comparison.",
    ),
    "E33_fold_safe": (
        {
            "thr_add": {"iba.thresholds": "add"},
            "thr_add_fs": {"iba.thresholds": "add", "iba.fold_safe": True},
            "thr_add_grow": {"iba.thresholds": "add", **GROW},
            "thr_add_grow_fs": {"iba.thresholds": "add", **GROW, "iba.fold_safe": True},
        },
        "Does choosing the cut points of 'x above t' inside each inner fold (so the folds that score formulas never "
        "saw the labels that chose them) change what the thresholds bring? Development splits only.",
    ),
}


def main() -> None:
    e12 = yaml.safe_load((EXP / "E12_confirmation.yaml").read_text())
    for name, (methods, question) in SPECS.items():
        datasets = []
        for ds in e12["datasets"]:
            entry = {k: v for k, v in ds.items() if k != "variants"}
            variants = {}
            for vname, ov in ds["variants"].items():
                if vname != "tuned_readable" and not vname.startswith("tuned_readable_s"):
                    continue
                sfx = vname[len("tuned_readable") :]
                variants[f"readable{sfx}"] = ov
                for m, extra in methods.items():
                    variants[f"{m}{sfx}"] = {**ov, **extra}
            datasets.append({**entry, "variants": variants})
        spec = {"name": name, "stage": "development", "question": question, "base": BASE, "datasets": datasets}
        out = EXP / f"{name}.yaml"
        out.write_text(yaml.safe_dump(spec, sort_keys=False, width=120))
        print(out.name, sum(len(d["variants"]) for d in datasets), "studies")


if __name__ == "__main__":
    main()
