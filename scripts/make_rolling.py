"""Write E13: the confirmation set-ups (E12, E15) re-run over several held-out windows instead of one.

Each task's final held-out part is cut into consecutive windows (time series: an expanding training set that ends
before each window, with the purge gap; other data: separate held-out parts), so the confirmation result comes
with a spread. A search set-up keeps its first seed; the set-ups are not changed.

    python scripts/make_rolling.py   # writes experiments/E13_rolling.yaml
"""

from __future__ import annotations

import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
SOURCES = ["E12_confirmation.yaml", "E15_second_datasets_confirmation.yaml"]


def main() -> None:
    datasets, base = [], None
    for name in SOURCES:
        spec = yaml.safe_load((ROOT / "experiments" / name).read_text())
        base = base or spec["base"]
        for ds in spec["datasets"]:
            variants = {}
            for v, ov in ds["variants"].items():
                m = re.match(r"(.*)_s(\d+)$", v)
                if (m and m.group(2) != "0") or v.startswith("raw_ebm"):  # EBM: up to 20 min per fit on the larger sets
                    continue
                variants[m.group(1) if m else v] = ov
            datasets.append({**{k: v for k, v in ds.items() if k != "variants"}, "variants": variants})
    spec = {
        "name": "E13_rolling",
        "stage": "rolling",
        "question": "Do the confirmation results hold over three held-out windows rather than one? The set-ups of "
        "E12 and E15, unchanged (first seed of each search set-up; EBM left out for its cost), each scored on three "
        "consecutive windows.",
        "base": {**base, "evaluation": {"windows": 3}},
        "datasets": datasets,
        "reference": "default_iba",
    }
    out = ROOT / "experiments" / "E13_rolling.yaml"
    out.write_text(yaml.safe_dump(spec, sort_keys=False, width=120))
    print(out, sum(len(d["variants"]) for d in datasets), "studies")


if __name__ == "__main__":
    main()
