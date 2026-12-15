"""Spec for E28, the generalized product fitted to the training rows (a copula).

Each confirmed readable set-up of the first nine tasks (E12, with the model on top and the link chosen in E23/E24) with
its generalized product as chosen (the product, i.e. independent attributes) or fitted to the training rows of each
split: the empirical copula (``iba.tnorm: copula``) or a Gumbel copula per statement (``iba.tnorm: gumbel``); see
``ibalab.algebra.CopulaProduct``. Development splits only.

    python scripts/make_copula.py            # experiments/E28_copula.yaml
"""

from __future__ import annotations

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
EXP = ROOT / "experiments"
BASE = {"iba": {"init": "correlation", "budget": 400}}
METHODS = {"copula": {"iba.tnorm": "copula"}, "gumbel": {"iba.tnorm": "gumbel"}}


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
        "name": "E28_copula",
        "stage": "development",
        "question": "Does a generalized product fitted to the training rows (their empirical copula, or a Gumbel "
        "copula per statement) do better than the product, which assumes independent attributes? Each confirmed "
        "readable set-up with each product; development splits only.",
        "base": BASE,
        "datasets": datasets,
    }
    out = EXP / f"{spec['name']}.yaml"
    out.write_text(yaml.safe_dump(spec, sort_keys=False, width=120))
    print(out.name, sum(len(d["variants"]) for d in datasets), "studies")


if __name__ == "__main__":
    main()
