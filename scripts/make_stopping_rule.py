"""Spec for E31, a stopping rule for grown statements instead of a fixed number and a 0.5 % gate.

* **readable**: the confirmed readable set-up of each of the first nine tasks (E12), unchanged (as in E27).
* **folds_g**: the same formula grown by statements chosen on the residual, as in E27's grow3, but a statement
  stays only if it lowers the loss on every inner fold AND the mean inner-fold score, literal penalty included,
  goes down; at most one statement per group (``iba.add_statements: -1``, ``iba.add_rule: folds``).
* **folds_g_cross2**: as folds_g, and the candidates include pairs of literals from two groups
  (``iba.cross_groups: 2``).

E27's grow3 and grow3_cross2 records are the comparison; readable records are shared with E27.

    python scripts/make_stopping_rule.py            # experiments/E31_stopping_rule.yaml
"""

from __future__ import annotations

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
EXP = ROOT / "experiments"
BASE = {"iba": {"init": "correlation", "budget": 400}}
METHODS = {
    "folds_g": {"iba.add_statements": -1, "iba.add_rule": "folds"},
    "folds_g_cross2": {"iba.add_statements": -1, "iba.add_rule": "folds", "iba.cross_groups": 2},
}


def main() -> None:
    e12 = yaml.safe_load((EXP / "E12_confirmation.yaml").read_text())
    datasets = []
    for ds in e12["datasets"]:
        entry = {k: v for k, v in ds.items() if k != "variants"}
        variants = {}
        for name, ov in ds["variants"].items():
            if name != "tuned_readable" and not name.startswith("tuned_readable_s"):
                continue
            sfx = name[len("tuned_readable") :]
            variants[f"readable{sfx}"] = ov
            for m, extra in METHODS.items():
                variants[f"{m}{sfx}"] = {**ov, **extra}
        datasets.append({**entry, "variants": variants})
    spec = {
        "name": "E31_stopping_rule",
        "stage": "development",
        "question": "Does a stopping rule (a grown statement must lower the loss on every inner fold and the penalised "
        "mean score; at most one per group) keep the gains of grown statements without the losses (occupancy with "
        "cross-group pairs)? Development splits only; E27's grow3 and grow3_cross2 are the comparison.",
        "base": BASE,
        "datasets": datasets,
    }
    out = EXP / f"{spec['name']}.yaml"
    out.write_text(yaml.safe_dump(spec, sort_keys=False, width=120))
    print(out.name, sum(len(d["variants"]) for d in datasets), "studies")


if __name__ == "__main__":
    main()
