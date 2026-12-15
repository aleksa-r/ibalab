"""Write the specs of Study 2 (rule transfer on matched pairs): do the statements learned on one dataset predict on
a second dataset with the same variables and the same task?

Each pair has a *source* (the domain's first dataset) and one or more *targets*. Per target, scored once on the
target's hold-out:

* ``L0_recipe``   the fixed recipe of Study 1 fitted on the target's development rows (reference);
* ``L1_frozen``   the source's statements AND weights, frozen; only the attributes' scaling is refitted on the target;
* ``L2_refit``    the source's statements frozen, the weights refitted on the target's development rows;
* ``L3_tuned``    the best of a small grid of IBA set-ups on the target's development splits (upper reference);
* ``default_iba`` and ``raw_linear`` as in Study 1.

Three phases, because the later specs are written from result files:

    python scripts/make_transfer.py sources    # experiments/T0_transfer_sources.yaml and T*_grid.yaml
    python -m ibalab.experiments run experiments/T0_transfer_sources.yaml experiments/T*_grid.yaml --jobs 8
    python -m ibalab.experiments report experiments/T*_grid.yaml
    python scripts/make_transfer.py targets    # experiments/T*_confirmation.yaml and T*_rolling.yaml
    python -m ibalab.experiments run experiments/T*_confirmation.yaml experiments/T*_rolling.yaml --jobs 8
    python -m ibalab.experiments report experiments/T*_confirmation.yaml experiments/T*_rolling.yaml
    python scripts/transfer_report.py          # docs/results/STUDY2_*.md

The protocol is pre-registered in docs/STUDY2_TRANSFER.md.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import pandas as pd
import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from ibalab.data.sources import BEIJING_SITES, SMD_MACHINES  # noqa: E402
from ibalab.evaluation import HIGHER_IS_BETTER  # noqa: E402
from ibalab.features import transform_of  # noqa: E402

BASE = {"iba": {"init": "correlation", "budget": 400}}
RECIPE = {"iba.scaler": "minmax", "iba.max_literals": "sqrt", "transforms.select": "auto"}
CLUSTERED = {"groups.mode": "auto", "groups.method": "varclus"}  # SMD: one unnamed block of metrics


def ds(id_: str, source: str, params: dict, kind: str, tf: list[str], **extra) -> dict:
    task = {"kind": kind}
    if extra.pop("rise", False):
        task["threshold_quantile"] = 0.8
    d = {"id": id_, "data": {"source": source, "params": params}, "task": task, "tf": tf}
    if extra.get("quarter_hourly"):  # 15-minute rows: a 24-hour window and a 1-hour lag, as on the hourly data
        d["transforms"] = {"windows": [96], "lags": [4]}
        extra.pop("quarter_hourly")
    d.update(extra)
    return d


def _beijing(kind: str) -> list[dict]:
    tf = ["raw", "diff"] if kind == "regression" else ["raw"]
    name = "change" if kind == "regression" else "frost"
    return [ds(f"beijing_{name}_{s}", "beijing", {"site": s}, kind, tf) for s in BEIJING_SITES]


def _ett(kind: str, quarter: bool) -> list[dict]:
    src, stations = ("ettm", ["ETTm1", "ETTm2"]) if quarter else ("ett", ["ETTh1", "ETTh2"])
    name = "change" if kind == "regression" else "rise"
    out = []
    for st in stations:
        params = {"station": st} if quarter else ({} if st == "ETTh1" else {})
        source = src if quarter else ("ett" if st == "ETTh1" else "ett2")
        out.append(
            ds(
                f"{st.lower()}_{name}",
                source,
                params,
                kind,
                ["raw", "diff"],
                rise=kind == "binary",
                quarter_hourly=quarter,
            )
        )
    return out


SMD = [ds(f"smd_{m}", "smd", {"machine": m}, "anomaly", ["raw", "rolling_std"], clustered=True) for m in SMD_MACHINES]
SKAB = {
    s: ds(f"skab_{s}", "skab", {"subset": s}, "anomaly", ["raw", "rolling_std"]) for s in ("valve1", "valve2", "other")
}
B_CHANGE, B_FROST = _beijing("regression"), _beijing("binary")
H_CHANGE, H_RISE, M_CHANGE, M_RISE = (
    _ett("regression", False),
    _ett("binary", False),
    _ett("regression", True),
    _ett("binary", True),
)

# spec group -> list of (source dataset, target datasets)
PAIRS: dict[str, list[tuple[dict, list[dict]]]] = {
    "T1_servers": [(SMD[0], SMD[1:])],
    "T2_weather": [(B_CHANGE[0], B_CHANGE[1:]), (B_FROST[0], B_FROST[1:])],
    "T3_energy": [
        (H_CHANGE[0], H_CHANGE[1:]),
        (H_RISE[0], H_RISE[1:]),
        (M_CHANGE[0], M_CHANGE[1:]),
        (M_RISE[0], M_RISE[1:]),
    ],
    "T4_industrial": [(SKAB["valve1"], [SKAB["valve2"], SKAB["other"]]), (SKAB["valve2"], [SKAB["other"]])],
}
QUESTIONS = {
    "T1_servers": "the statements of server machine-1-1 on the other 27 SMD machines (same 38 metrics)",
    "T2_weather": "the statements of the Aotizhongxin station on the other 11 Beijing stations (same variables, "
    "both tasks)",
    "T3_energy": "the statements of ETTh1 on ETTh2 and of ETTm1 on ETTm2 (same variables, both tasks)",
    "T4_industrial": "the statements of the SKAB valve1 experiments on valve2 and on the other experiments, and of "
    "valve2 on the others",
}


def entry(d: dict) -> dict:
    """A dataset entry of a spec, without the helper keys."""
    out = {"id": d["id"], "data": d["data"], "task": d["task"]}
    if "transforms" in d:
        out["transforms"] = d["transforms"]
    return out


def recipe(d: dict) -> dict:
    return {"transforms.default": d["tf"], **RECIPE, **(CLUSTERED if d.get("clustered") else {})}


def plain(d: dict) -> dict[str, dict]:
    return {
        "default_iba": {"transforms.default": d["tf"], "iba.per_class": False},
        "raw_linear": {"transforms.default": d["tf"], "iba.representation": "raw"},
    }


def grid(d: dict) -> dict:
    """The small target-tuning grid (L3): scaling x literal limit x transformations, 8 set-ups per target."""
    return {
        "scaler": {"rank": {"iba.scaler": "rank"}, "minmax": {"iba.scaler": "minmax"}},
        "lit": {"L2": {"iba.max_literals": 2}, "sqrt": {"iba.max_literals": "sqrt"}},
        "tf": {
            "fixed": {"transforms.default": d["tf"]},
            "auto": {"transforms.default": d["tf"], "transforms.select": "auto"},
        },
    }


def _dump(spec: dict, name: str) -> None:
    out = ROOT / "experiments" / f"{name}.yaml"
    out.write_text(yaml.safe_dump(spec, sort_keys=False, width=120))
    n = sum(len(d.get("variants", {})) for d in spec["datasets"])
    if "grid" in spec or any("grid" in d for d in spec["datasets"]):
        n = sum(8 for _ in spec["datasets"])
    print(out, n, "studies")


def write_sources() -> None:
    seen, datasets = set(), []
    for pairs in PAIRS.values():
        for src, _ in pairs:
            if src["id"] in seen:
                continue
            seen.add(src["id"])
            datasets.append({**entry(src), "variants": {"recipe": recipe(src), **plain(src)}})
    spec = {
        "name": "T0_transfer_sources",
        "stage": "confirmation",
        "question": "Study 2, the sources: the fixed recipe of Study 1 fitted on each source dataset's development "
        "rows (its statements and weights are then carried to the matched targets), next to the default IBA model "
        "and the linear model on the source's own hold-out.",
        "base": BASE,
        "datasets": datasets,
        "reference": "recipe",
        "show_formulas": ["recipe"],
    }
    _dump(spec, spec["name"])
    for group, pairs in PAIRS.items():
        seen, datasets = set(), []
        for _, targets in pairs:
            for t in targets:
                if t["id"] in seen:
                    continue
                seen.add(t["id"])
                e = entry(t)
                if t.get("clustered"):
                    e["groups"] = {"mode": "auto", "method": "varclus"}
                datasets.append({**e, "grid": grid(t)})
        spec = {
            "name": f"{group}_grid",
            "stage": "development",
            "question": f"Study 2, L3 on {group.split('_', 1)[1]}: a small grid of IBA set-ups (rank or min-max "
            "attributes x two or sqrt(n) literals x the fixed or automatically chosen transformations) on each "
            "target's development splits; the best set-up per target is confirmed as L3_tuned.",
            "base": BASE,
            "datasets": datasets,
        }
        _dump(spec, spec["name"])


def source_record(src: dict, root: Path) -> dict:
    path = root / "T0_transfer_sources" / "confirmation" / src["id"] / "recipe.json"
    rec = json.loads(path.read_text())
    last = rec["splits"][-1]
    for k in ("formula_dict", "groups", "linear_model"):
        if not last.get(k):
            raise SystemExit(f"{path} has no {k}: rerun the source recipe with the current code")
    return last


def transfer_variants(src: dict, root: Path, suffix: str = "") -> dict[str, dict]:
    last = source_record(src, root)
    formula = last["formula_dict"]
    used = {transform_of(n) for g in formula.values() for n in g["asserted"] + g["negated"]}
    frozen_statements = {
        "transforms.default": sorted(used | {"raw"}, key=lambda t: (t != "raw", t)),
        "groups.mode": "manual",
        "groups.manual": last["groups"],
        "iba.scaler": "minmax",
        "iba.init": "manual",
        "iba.manual_formula": formula,
        "iba.search": "none",
    }
    lm = last["linear_model"]
    return {
        f"L1_frozen{suffix}": {
            **frozen_statements,
            "iba.weights": "manual",
            "iba.manual_weights": lm["weights"],
            "iba.manual_intercept": lm["intercept"],
        },
        f"L2_refit{suffix}": dict(frozen_statements),
    }


def tuned_variant(group: str, target: dict) -> dict:
    """L3: the grid set-up with the best development result for this target."""
    csv = ROOT / "docs" / "results" / f"{group}_grid_development.csv"
    res = pd.read_csv(csv)
    g = res[res.dataset == target["id"]].dropna(subset=["value"])
    if len(g) < 8:
        raise SystemExit(f"{csv}: {target['id']} has {len(g)} of 8 grid results")
    hi = g["primary"].iloc[0] in HIGHER_IS_BETTER
    best = g.sort_values("value", ascending=not hi, kind="stable")["variant"].iloc[0]
    scaler, lit, tf = best.split(".")
    ov = {"iba.scaler": scaler, "iba.max_literals": 2 if lit == "L2" else "sqrt", "transforms.default": target["tf"]}
    if tf == "auto":
        ov["transforms.select"] = "auto"
    if target.get("clustered"):
        ov.update(CLUSTERED)
    ov["_from"] = best  # documentation only: removed below
    return ov


def write_targets(root: Path) -> None:
    for group, pairs in PAIRS.items():
        datasets: dict[str, dict] = {}
        chosen: dict[str, str] = {}  # target -> the grid set-up confirmed as L3 (documentation; not a config key)
        for src, targets in pairs:
            for t in targets:
                d = datasets.setdefault(t["id"], {**entry(t), "variants": {}})
                if not d["variants"]:
                    l3 = tuned_variant(group, t)
                    chosen[t["id"]] = l3.pop("_from")
                    d["variants"]["L0_recipe"] = recipe(t)
                    d["variants"]["L3_tuned"] = l3
                sources_of_t = [s["id"] for s, ts in pairs if any(x["id"] == t["id"] for x in ts)]
                suffix = f"_{src['id'].split('_', 1)[1]}" if len(sources_of_t) > 1 else ""
                d["variants"].update(transfer_variants(src, root, suffix))
                d["variants"].update(plain(t))
        for d in datasets.values():  # a fixed, readable order of the variants
            order = (
                ["L0_recipe"]
                + sorted(v for v in d["variants"] if v.startswith("L1"))
                + sorted(v for v in d["variants"] if v.startswith("L2"))
            )
            order += ["L3_tuned", "default_iba", "raw_linear"]
            d["variants"] = {v: d["variants"][v] for v in order}
        what = QUESTIONS[group]
        for stage, extra in (("confirmation", {}), ("rolling", {"evaluation": {"windows": 3}})):
            spec = {
                "name": f"{group}_{stage}",
                "stage": stage,
                "question": f"Study 2: do the statements transfer? {what}. L0: the fixed recipe on the target; L1: the "
                "source's statements and weights frozen (only the attributes' scaling refitted); L2: the source's "
                "statements with the weights refitted; L3: the best of a small grid on the target's development "
                "splits; plus the default IBA model and the linear model."
                + (" Each scored on three consecutive hold-out windows." if stage == "rolling" else ""),
                "base": {**BASE, **extra},
                "datasets": list(datasets.values()),
                "reference": "L0_recipe",
                "l3_from_grid": chosen,
                "show_formulas": ["L0_recipe"]
                + sorted({v for d in datasets.values() for v in d["variants"] if v.startswith("L2")}),
            }
            _dump(spec, spec["name"])


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("phase", choices=["sources", "targets"])
    ap.add_argument("--root", default="results")
    a = ap.parse_args()
    if a.phase == "sources":
        write_sources()
    else:
        write_targets(Path(a.root))


if __name__ == "__main__":
    main()
