"""Specs for E37's hold-out step (expansion/analysis.yaml), from the finished selection runs.

``holdout``: for each of the 66 confirmation tasks, each model's setting chosen on the task's development splits
(E37_confirmation_selection) is fitted once on all development rows and scored once on the hold-out: IBA (the
recipe's grid only, a tie to fewer literals), the default IBA model and each comparison model (a tie to the first in
grid order). The 6 IBA-DR development partners run the same way from E36 (grid only), so that their statements,
fitted on all their development weeks, exist for the carry-over.

``carryover``: for each IBA-DR confirmation series, the partner's statements from its hold-out fit, used as they are
(``iba.fixed_statements``), with the partner's setting; only the scaling and the model on top are refitted on the
series' development weeks; scored on the series' hold-out weeks.

    python scripts/make_confirmation_holdout.py holdout E37_SEL_DIR E36_DIR E37_SPEC E36_SPEC OUT
    python scripts/make_confirmation_holdout.py carryover HOLDOUT_DIR HOLDOUT_SPEC PREPARED_DIR OUT
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import yaml

PRIMARY = {
    "regression": "rmse",
    "binary": "log_loss",
    "anomaly": "pr_auc",
    "multiclass": "log_loss",
    "multilabel": "log_loss",
}
GRID = re.compile(r"^iba\.G\d\d(\.C[0-9.]+)?$")


def chosen(results: Path, dataset: dict) -> dict[str, str]:
    """Family -> the variant chosen on the development splits."""
    order = list(dataset["variants"])
    rows = []
    for p in (results / dataset["id"]).glob("*.json"):
        j = json.loads(p.read_text())
        v = j["id"].split("/", 1)[1]
        if v not in dataset["variants"] or (v.startswith("iba.") and not GRID.match(v)):
            continue
        kind = j["config"]["task"]["kind"]
        val = j["metrics"].get(PRIMARY[kind], np.nan)
        lits = [
            s.get("n_literals") for s in j.get("splits", []) if isinstance(s, dict) and s.get("n_literals") is not None
        ]
        rows.append(
            {
                "variant": v,
                "family": v.split(".")[0],
                "key": -val if kind == "anomaly" else val,
                "lits": float(np.mean(lits)) if (lits and v.startswith("iba.")) else 0.0,
                "order": order.index(v),
            }
        )
    df = pd.DataFrame(rows).dropna(subset=["key"])
    df = df.sort_values(["family", "key", "lits", "order"])
    return dict(zip(df.groupby("family").head(1)["family"], df.groupby("family").head(1)["variant"]))


def holdout(sel_dir: Path, e36_dir: Path, e37_spec: Path, e36_spec: Path, out: Path) -> None:
    s37 = yaml.safe_load(e37_spec.read_text())
    s36 = yaml.safe_load(e36_spec.read_text())
    datasets, log = [], {}
    for d in s37["datasets"]:
        ch = chosen(sel_dir, d)
        log[d["id"]] = ch
        datasets.append(
            {**{k: v for k, v in d.items() if k != "variants"}, "variants": {v: d["variants"][v] for v in ch.values()}}
        )
    for d in s36["datasets"]:
        if not d["id"].startswith("iba_dr_"):
            continue
        ch = chosen(e36_dir, d)
        v = ch["iba"]
        log[d["id"]] = {"iba": v}
        datasets.append({**{k: x for k, x in d.items() if k != "variants"}, "variants": {v: d["variants"][v]}})
    spec = {
        "name": "E37_confirmation_holdout",
        "stage": "confirmation",
        "question": "E37's hold-out step: each model's setting chosen on the development splits, fitted on all "
        "development rows and scored once on the hold-out (66 confirmation tasks), and the 6 IBA-DR development "
        "partners' E36 winners, whose statements the carry-over uses.",
        "base": s37["base"],
        "datasets": datasets,
    }
    out.write_text(yaml.safe_dump(spec, sort_keys=False, width=120))
    (out.parent / (out.stem + "_chosen.json")).write_text(json.dumps(log, indent=1))
    print(out.name, len(datasets), "tasks,", sum(len(d["variants"]) for d in datasets), "studies")


def carryover(hold_dir: Path, hold_spec: Path, prepared: Path, out: Path) -> None:
    spec = yaml.safe_load(hold_spec.read_text())
    by_id = {d["id"]: d for d in spec["datasets"]}
    datasets = []
    for src in sorted(i for i in by_id if i.startswith("iba_dr_") and (prepared / f"{i}.json").exists()):
        meta = json.loads((prepared / f"{src}.json").read_text())
        if meta["pool"] != "development":
            continue
        dst = meta["partner"]
        (variant,) = by_id[src]["variants"]
        j = json.loads((hold_dir / src / f"{variant}.json").read_text())
        formula = j["splits"][0]["formula_dict"]
        cfg = {
            **by_id[src]["variants"][variant],
            "iba.fixed_statements": formula,
            "iba.thresholds": "off",
            "iba.add_statements": 0,
        }
        target = by_id[dst]
        datasets.append(
            {**{k: v for k, v in target.items() if k != "variants"}, "variants": {f"carry_over.{src}.{variant}": cfg}}
        )
    spec_out = {
        "name": "E37_carry_over",
        "stage": "confirmation",
        "question": "IBA-DR carry-over: each confirmation series with its development partner's statements "
        "(fitted on all the partner's development weeks) used as they are; only the scaling and the model on top are "
        "refitted on the series' development weeks; scored on its hold-out weeks.",
        "base": spec["base"],
        "datasets": datasets,
    }
    out.write_text(yaml.safe_dump(spec_out, sort_keys=False, width=120))
    print(out.name, len(datasets), "studies")


def main() -> None:
    mode, *a = sys.argv[1:]
    if mode == "holdout":
        holdout(*map(Path, a))
    elif mode == "carryover":
        carryover(*map(Path, a))
    else:
        raise SystemExit("mode: holdout | carryover")


if __name__ == "__main__":
    main()
