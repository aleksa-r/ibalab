"""Spec for E29, the shapes of the attributes.

Each confirmed readable set-up of the first nine tasks (E12, with the model on top and the link chosen in E23/E24) with
its attributes as chosen ("x high": a ramp from the training minimum to the maximum, or the rank) and:

* **thr_add**: "x above t" next to "x high" for every variable, a soft step at the cut point t that best separates
  the target on the training rows (per class for per-class formulas), rising across the 10 % of rows around t
  (``iba.thresholds: add``);
* **thr_replace**: "x above t" instead of "x high" (``iba.thresholds: replace``);
* **cauchy** (set-ups with "about" attributes only): "x about v" as 1 / (1 + z^2) instead of exp(-z^2 / 2), whose
  heavier tails keep the log link from extreme values far from v (``iba.about_shape: cauchy``).

Development splits only.

    python scripts/make_attribute_shapes.py            # experiments/E29_attribute_shapes.yaml
"""

from __future__ import annotations

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
EXP = ROOT / "experiments"
BASE = {"iba": {"init": "correlation", "budget": 400}}
METHODS = {"thr_add": {"iba.thresholds": "add"}, "thr_replace": {"iba.thresholds": "replace"}}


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
            if ov.get("iba.about"):
                variants[f"cauchy{sfx}"] = {**ov, "iba.about_shape": "cauchy"}
        datasets.append({**entry, "variants": variants})
    spec = {
        "name": "E29_attribute_shapes",
        "stage": "development",
        "question": "Do other attribute shapes help? Each confirmed readable set-up with 'x above t' soft steps at "
        "learned cut points added to or replacing 'x high', and (with 'about' attributes) a heavier-tailed 'about'; "
        "development splits only.",
        "base": BASE,
        "datasets": datasets,
    }
    out = EXP / f"{spec['name']}.yaml"
    out.write_text(yaml.safe_dump(spec, sort_keys=False, width=120))
    print(out.name, sum(len(d["variants"]) for d in datasets), "studies")


if __name__ == "__main__":
    main()
