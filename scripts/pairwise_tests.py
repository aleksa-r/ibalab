"""Paired tests of readable IBA against every other model on the held-out rows (E12, E15), for HEAD_TO_HEAD.md.

For each task scored by a per-row loss (squared error or log loss) and each model with per-row losses kept, the
mean loss difference (IBA - model) on identical test rows with a moving-block bootstrap 95 % interval (blocks of
24 rows, as in the experiment reports). Search set-ups are averaged over their seeds row by row. A comparison model
tuned in development (``raw_<model>_tuned``) stands in for its untuned version, as in the README.

    python scripts/pairwise_tests.py --root results     # -> docs/results/pairwise_tests.csv
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from ibalab.evaluation import PRIMARY, block_bootstrap_ci  # noqa: E402
from ibalab.experiments import load_results, load_spec  # noqa: E402

SPECS = ["E12_confirmation", "E15_second_datasets_confirmation"]
READABLE = ("tuned_readable", "recipe")


def losses(recs: list[dict]) -> dict[tuple[str, str], pd.Series]:
    """(task, family) -> mean per-row loss over seeds; families whose files lack per-row losses are dropped."""
    parts: dict[tuple[str, str], list[pd.Series]] = {}
    for r in recs:
        p = Path(r["_loss_path"])
        if not p.exists():
            continue
        task, variant = r["id"].split("/")
        fam = re.sub(r"_s\d+$", "", variant)
        s = pd.read_parquet(p).set_index("row")["loss"]
        parts.setdefault((task, fam), []).append(s)
    return {k: pd.concat(v, axis=1).mean(axis=1) for k, v in parts.items()}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default="results")
    root = ap.parse_args().root
    rows = []
    for name in SPECS:
        spec = load_spec(ROOT / "experiments" / f"{name}.yaml")
        recs = load_results(spec, root)
        prim = {r["id"].split("/")[0]: PRIMARY[r["config"]["task"]["kind"]] for r in recs}
        L = losses(recs)
        tasks = sorted({t for t, _ in L})
        for task in tasks:
            if prim.get(task) == "pr_auc":
                continue  # scored by PR-AUC, which has no per-row loss
            read = next((L[(task, f)] for f in READABLE if (task, f) in L), None)
            if read is None:
                continue
            fams = {f for t, f in L if t == task}
            for fam in sorted(fams):
                if fam in READABLE or fam.startswith(("tuned_", "best", "recipe_")):
                    continue
                if not fam.endswith("_tuned") and f"{fam}_tuned" in fams:
                    continue  # the tuned version stands in for it
                other = L[(task, fam)]
                j = pd.concat([read.rename("a"), other.rename("b")], axis=1, join="inner").sort_index()
                d = (j["a"] - j["b"]).to_numpy()
                lo, hi = block_bootstrap_ci(d, 24)
                rows.append(
                    {
                        "source": name,
                        "task": task,
                        "model": fam.removesuffix("_tuned"),
                        "tuned": fam.endswith("_tuned"),
                        "n": len(d),
                        "mean_diff": float(d.mean()),
                        "ci_low": lo,
                        "ci_high": hi,
                    }
                )
    out = ROOT / "docs" / "results" / "pairwise_tests.csv"
    pd.DataFrame(rows).to_csv(out, index=False)
    print(out, len(rows), "tests")


if __name__ == "__main__":
    main()
