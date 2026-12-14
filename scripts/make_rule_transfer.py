"""Write E22: do the learned statements travel? ETTh1's confirmed readable statements, used unchanged on ETTh2.

ETTh1 and ETTh2 are two transformers with the same eleven variables and the same two tasks, so the statements learned
on ETTh1 (E12, final split, fitted on all ETTh1 development rows) can be applied to ETTh2 as they are. Only the
min-max or rank scaling of the attributes and the weights of the linear model are refitted, on ETTh2's development
rows; the result is scored once on ETTh2's hold-out, next to ETTh2's own recipe (E15), the default IBA model and
the linear model on the same rows.

    python scripts/make_rule_transfer.py --root results   # E12 records -> experiments/E22_rule_transfer.yaml
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
PAIRS = {"ett_change": "ett2_change", "ett_rise": "ett2_rise"}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default="results")
    root = Path(ap.parse_args().root)
    e15 = yaml.safe_load((ROOT / "experiments" / "E15_second_datasets_confirmation.yaml").read_text())
    datasets = []
    for src, dst in PAIRS.items():
        rec = json.loads((root / "E12_confirmation" / "confirmation" / src / "tuned_readable.json").read_text())
        last, iba = rec["splits"][-1], rec["config"]["iba"]
        target = next(d for d in e15["datasets"] if d["id"] == dst)
        variants = {k: target["variants"][k] for k in ("recipe", "default_iba", "raw_linear")}
        variants["transfer"] = {
            "transforms.default": ["raw", "diff", "zscore", "lag"],  # every derived column the statements may use
            "groups.mode": "manual",
            "groups.manual": last["groups"],
            "iba.scaler": iba["scaler"],
            "iba.tnorm": iba["tnorm"],
            "iba.init": "manual",
            "iba.manual_formula": last["formula_dict"],
            "iba.search": "none",
        }
        datasets.append({"id": dst, "data": target["data"], "task": target["task"], "variants": variants})
    spec = {
        "name": "E22_rule_transfer",
        "stage": "confirmation",
        "question": "Do the statements learned on ETTh1 (E12) predict on ETTh2, a second transformer with the same "
        "variables and tasks, when only the attribute scaling and the weights are refitted on ETTh2's development "
        "rows? Compared with ETTh2's own recipe (E15), the default IBA model and the linear model.",
        "base": e15["base"],
        "datasets": datasets,
        "reference": "recipe",
        "show_formulas": ["transfer", "recipe"],
    }
    out = ROOT / "experiments" / "E22_rule_transfer.yaml"
    out.write_text(yaml.safe_dump(spec, sort_keys=False, width=120))
    print(out)


if __name__ == "__main__":
    main()
