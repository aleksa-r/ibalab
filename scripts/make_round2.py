"""Write the round-2 stage-B spec (E10) from the stage-A grid results (E9, and E16 for the multiclass tasks).

For every task it takes the three best *readable* set-ups (linear model, grouped formulas) and the best set-up
overall, and runs each without search, with the bee-colony search from the correlation start (three seeds), with
the transformations chosen per group automatically, and, where the groups are the expert ones, with the search
started from the stored language-model formula.

    python scripts/make_round2.py   # reads the E9 summary and the E16 results, writes experiments/E10_search.yaml
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd
import yaml

ROOT = Path(__file__).resolve().parents[1]
E9 = yaml.safe_load((ROOT / "experiments" / "E9_tuning.yaml").read_text())
HIGHER = {"pr_auc"}
PRIOR = {
    "ett_change": "ett_change",
    "ett_rise": "ett_rise",
    "jena_change": "jena_change",
    "jena_frost": "jena_frost",
    "skab": "skab",
    "occupancy": "occupancy",
    "crop": "crop",
    "skippd": "skippd",
    "dsads": "dsads",
}


E16 = yaml.safe_load((ROOT / "experiments" / "E16_multiclass_tuning.yaml").read_text())
AXES16 = ["scaler", "groups", "lit", "about", "link", "est"]


def overrides(ds: dict, name: str, spec: dict = E9) -> dict:
    """Dotted overrides of a grid variant name (dataset axes after the global ones, as the grid names them)."""
    grid = {**spec["grid"], **{k: v for k, v in ds.get("grid", {}).items() if k not in spec["grid"]}}
    axes = list(spec["grid"]) + [k for k in ds.get("grid", {}) if k not in spec["grid"]]
    out = {}
    for axis, part in zip(axes, name.split(".")):
        out.update(grid[axis][part])
    return out


def main() -> None:
    res = pd.read_csv(ROOT / "docs" / "results" / "E9_tuning_summary.csv").assign(source="E9")
    e16 = pd.read_csv(ROOT / "docs" / "results" / "E16_multiclass_tuning_development.csv")
    parts = e16["variant"].str.split(".", expand=True)
    e16["groups"], e16["model"] = parts[1], parts[5]
    e16["source"] = "E16"
    res = pd.concat([res, e16], ignore_index=True)
    datasets, picked = [], {}
    for ds in E9["datasets"]:
        g = res[res.dataset == ds["id"]]
        hi = g["primary"].iloc[0] in HIGHER
        g = g.sort_values("value", ascending=not hi)
        readable = g[(g.model == "linear") & (g.groups != "singletons")].head(3)["variant"].tolist()
        overall = g["variant"].iloc[0]
        picks = list(dict.fromkeys(readable + [overall]))
        variants = {}
        origin = dict(zip(g["variant"], g["source"]))
        ds16 = next((d for d in E16["datasets"] if d["id"] == ds["id"]), None)
        for i, v in enumerate(picks):
            tag = f"r{i + 1}" if v in readable else "best"
            ov = overrides(ds16, v, E16) if origin[v] == "E16" else overrides(ds, v)
            variants[f"{tag}_none"] = {**ov, "iba.search": "none"}
            for s in (0, 1, 2):
                variants[f"{tag}_abc_s{s}"] = {**ov, "iba.search": "abc", "iba.seed": s}
            if tag == "r1":
                variants[f"{tag}_autotf"] = {**ov, "transforms.select": "auto"}
                variants[f"{tag}_autotf_abc_s0"] = {**ov, "transforms.select": "auto", "iba.search": "abc"}
            if ov.get("groups.mode") == "source":
                variants[f"{tag}_llm_abc_s0"] = {
                    **ov,
                    "iba.init": "llm",
                    "iba.search": "abc",
                    "iba.llm_formula_file": f"priors/{PRIOR[ds['id']]}_draw0.yaml",
                }
        entry = {k: v for k, v in ds.items() if k != "grid"}
        entry["variants"] = variants
        picked[ds["id"]] = {f"r{i + 1}" if v in readable else "best": f"{origin[v]}: {v}" for i, v in enumerate(picks)}
        datasets.append(entry)
    spec = {
        "name": "E10_search",
        "question": "Round 2, stage B: on the best set-ups of stage A (E9; E16 for crop and dsads), does the formula "
        "search help, how much "
        "does it vary with the seed, and do automatic per-group transformations or the language-model "
        "start add anything? Development splits only.",
        "base": {"iba": {"init": "correlation", "budget": 400}},
        "picked_from_E9": picked,
        "datasets": datasets,
    }
    out = ROOT / "experiments" / "E10_search.yaml"
    out.write_text(yaml.safe_dump(spec, sort_keys=False, width=120))
    print(out, sum(len(d["variants"]) for d in datasets), "studies")


if __name__ == "__main__":
    main()
