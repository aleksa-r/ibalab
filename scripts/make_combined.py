"""Specs for E30, the method improvements of E27-E29 together.

Development: each confirmed readable set-up of the first nine tasks (E12, with the model on top and the link chosen in
E23/E24) crossed with the two improvements that moved accuracy in E27 and E29:

* attributes: as chosen (``off``), "x above t" soft steps added (``add``) or instead of "x high" (``replace``);
* statements: as chosen (``none``), grown by up to three statements within groups (``grow3``), or within and across
  groups (``grow3_cross2``).

``off.none`` is the readable set-up itself. The best combination per task (mean over seeds where the search is
seeded; ties go to the simpler one, in the order above) is run once on the hold-out next to the readable set-up.

    python scripts/make_combined.py development      # experiments/E30_combined.yaml
    python scripts/make_combined.py confirmation     # experiments/E30_combined_confirmation.yaml (needs the csv)
"""

from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd
import yaml

ROOT = Path(__file__).resolve().parents[1]
EXP = ROOT / "experiments"
DOCS = ROOT / "docs" / "results"
BASE = {"iba": {"init": "correlation", "budget": 400}}
ATTRIBUTES = {"off": {}, "add": {"iba.thresholds": "add"}, "replace": {"iba.thresholds": "replace"}}
STATEMENTS = {
    "none": {},
    "grow3": {"iba.add_statements": 3},
    "grow3_cross2": {"iba.add_statements": 3, "iba.cross_groups": 2},
}
ORDER = [f"{a}.{s}" for a in ATTRIBUTES for s in STATEMENTS]  # simplest first
LOWER_IS_BETTER = {"regression": True, "binary": True, "multiclass": True, "anomaly": False}


def _readable() -> list[tuple[dict, dict[str, dict]]]:
    e12 = yaml.safe_load((EXP / "E12_confirmation.yaml").read_text())
    out = []
    for ds in e12["datasets"]:
        entry = {k: v for k, v in ds.items() if k != "variants"}
        fams = {
            name[len("tuned_readable") :]: ov
            for name, ov in ds["variants"].items()
            if name == "tuned_readable" or name.startswith("tuned_readable_s")
        }
        out.append((entry, fams))
    return out


def development() -> dict:
    datasets = []
    for entry, fams in _readable():
        variants = {}
        for sfx, ov in fams.items():
            for a, ao in ATTRIBUTES.items():
                for s, so in STATEMENTS.items():
                    variants[f"{a}.{s}{sfx}"] = {**ov, **ao, **so}
        datasets.append({**entry, "variants": variants})
    return {
        "name": "E30_combined",
        "stage": "development",
        "question": "Do threshold attributes and grown statements add up? Each confirmed readable set-up with its "
        "attributes as chosen, with 'x above t' added or instead of 'x high', crossed with its statements as chosen, "
        "grown within groups, or grown within and across groups; development splits only.",
        "base": BASE,
        "datasets": datasets,
    }


def pick(dev: pd.DataFrame) -> dict[str, str]:
    """Best combination per task: mean over seeds; ties go to the simpler combination."""
    out = {}
    for ds, g in dev.groupby("dataset"):
        kind = g.task.iloc[0]
        m = g.groupby("combination").value.mean()
        best = m.min() if LOWER_IS_BETTER[kind] else m.max()
        out[ds] = next(c for c in ORDER if c in m.index and abs(m[c] - best) <= 1e-12)
    return out


def confirmation() -> dict:
    dev = pd.read_csv(DOCS / "E30_combined_development.csv")
    dev["combination"] = dev.variant
    picks = pick(dev)
    spec = development()
    datasets = []
    for ds in spec["datasets"]:
        keep = {"off.none", picks[ds["id"]]}
        variants = {v: ov for v, ov in ds["variants"].items() if v.split("_s")[0] in keep or v in keep}
        datasets.append({**{k: v for k, v in ds.items() if k != "variants"}, "variants": variants})
    return {
        "name": "E30_combined_confirmation",
        "stage": "confirmation",
        "question": "E30 on the hold-out: the combination chosen in development next to the readable set-up.",
        "chosen_in_development": picks,
        "base": BASE,
        "datasets": datasets,
    }


def main() -> None:
    stage = sys.argv[1] if len(sys.argv) > 1 else "development"
    spec = development() if stage == "development" else confirmation()
    out = EXP / f"{spec['name']}.yaml"
    out.write_text(yaml.safe_dump(spec, sort_keys=False, width=120))
    print(out.name, sum(len(d["variants"]) for d in spec["datasets"]), "studies")


if __name__ == "__main__":
    main()
