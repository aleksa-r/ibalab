"""Spec for E27, statements chosen beyond one conjunction per group.

* **readable**: the confirmed readable set-up of each of the first nine tasks (E12, with the model on top and the
  link chosen in E23/E24), unchanged: one conjunction per group (or per slot), from the correlation start and, where
  chosen, the search.
* **grow3**: the same formula, then up to three more statements, each the candidate (a conjunction of one group's
  attributes, up to the group's literal limit) that best explains what the formula leaves unexplained, kept only if
  it lowers the inner-fold score by at least 0.5 % (``iba.add_statements: 3``).
* **grow3_cross2**: as grow3, and the candidates include pairs of literals from two groups (each group's two
  strongest literals, ``iba.cross_groups: 2``), the only statements that express an interaction between groups.
* **sparse10**: no formula search: up to ten statements read off a lasso path over many candidate statements
  (``iba.selection: sparse``, ``iba.sparse_choice: cap``, ``iba.max_statements: 10``), RuleFit's recipe with IBA
  statements as the rules.

    python scripts/make_statement_growth.py            # experiments/E27_statement_growth.yaml
"""

from __future__ import annotations

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
EXP = ROOT / "experiments"
BASE = {"iba": {"init": "correlation", "budget": 400}}
METHODS = {
    "grow3": {"iba.add_statements": 3},
    "grow3_cross2": {"iba.add_statements": 3, "iba.cross_groups": 2},
}
SPARSE = {"sparse10": {"iba.selection": "sparse", "iba.sparse_choice": "cap", "iba.max_statements": 10}}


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
            if sfx in ("", "_s0"):  # no search: one run is enough
                for m, extra in SPARSE.items():
                    variants[m] = {**ov, **extra}
        datasets.append({**entry, "variants": variants})
    spec = {
        "name": "E27_statement_growth",
        "stage": "development",
        "question": "Do more statements than one conjunction per group help? Each confirmed readable set-up as it is, "
        "grown by up to three statements chosen on the residual (within groups, or also across groups), or replaced by "
        "up to ten statements read off a lasso path over many candidate statements; development splits only.",
        "base": BASE,
        "datasets": datasets,
    }
    out = EXP / f"{spec['name']}.yaml"
    out.write_text(yaml.safe_dump(spec, sort_keys=False, width=120))
    print(out.name, sum(len(d["variants"]) for d in datasets), "studies")


if __name__ == "__main__":
    main()
