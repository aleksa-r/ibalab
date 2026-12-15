"""Overview of the method pilots E27-E30 on the development splits: docs/results/METHOD_PILOTS.md (and .csv).

For every task of the first nine, the confirmed readable set-up against each change tried in E27 (more statements),
E28 (a copula as the generalized product), E29 (threshold attributes, a heavier-tailed "about") and E30 (thresholds and
grown statements together), and the comparison models tuned on the same development splits (E19). Values are means
over the search seeds where the readable set-up has a seeded search; "gain" is the improvement over the readable
set-up in % of its value (positive = better, for losses and for PR-AUC alike). Literals: per split, all statements
(all classes for per-class formulas). Stability: mean Jaccard overlap of the literal sets of the four development
splits, a cut point or typical value counted as the same literal ("x above t", "x about v").

Every variant and its readable reference were run in the same environment (the quick tasks in one, the four slow
ones on another), since library versions can move a near-tie in the formula search.

    python scripts/method_pilots_report.py [--root results]
"""

from __future__ import annotations

import argparse
import itertools
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from ibalab.experiments import load_results, load_spec  # noqa: E402

DOCS = ROOT / "docs" / "results"
PRIM = {"regression": "rmse", "binary": "log_loss", "multiclass": "log_loss", "anomaly": "pr_auc"}
CUT = re.compile(r" (above|about) [-+0-9.e]+")
SPECS = {
    "E27_statement_growth": {"grow3": "grow3", "grow3_cross2": "grow3 + cross", "sparse10": "sparse, 10"},
    "E28_copula": {"gumbel": "Gumbel copula", "copula": "empirical copula"},
    "E29_attribute_shapes": {
        "thr_add": "thresholds, add",
        "thr_replace": "thresholds, replace",
        "cauchy": "Cauchy about",
    },
    "E30_combined": {
        "add.grow3": "add + grow3",
        "add.grow3_cross2": "add + grow3 + cross",
        "replace.grow3": "replace + grow3",
        "replace.grow3_cross2": "replace + grow3 + cross",
    },
}
COMPARATORS = ("lasso", "rulefit", "lightgbm", "xgboost")
TASKS = ["ett_change", "ett_rise", "jena_change", "jena_frost", "skab", "occupancy", "crop", "skippd", "dsads"]


def _lits(formula: dict) -> set:
    out = set()
    for text in formula.values():
        for tok in text.split(" AND "):
            neg = " NOT " in tok
            base = tok.replace(" NOT high", "").replace(" high", "").replace(" NOT ", " ")
            out.add(("-" if neg else "+") + CUT.sub(r" \1 v", base.strip()))
    return out


def _describe(rec: dict) -> tuple[float, float]:
    """Mean literals per split and literal stability across the splits."""
    if "literal_stability" in rec:  # a record summarised where it was run
        k = [s.get("n_literals", np.nan) for s in rec["splits"]]
        stab = rec["literal_stability"]
        return float(np.mean(k)) if k else np.nan, np.nan if stab is None else float(stab)
    sets, k = [], []
    for s in rec["splits"]:
        if s.get("formula"):
            sets.append(_lits(s["formula"]))
            k.append(s.get("n_literals", np.nan))
        elif s.get("formula_per_class"):
            sets.append({f"{c}:{x}" for c, f in s["formula_per_class"].items() for x in _lits(f)})
            k.append(sum(len(t.split(" AND ")) for f in s["formula_per_class"].values() for t in f.values()))
    jac = [len(a & b) / len(a | b) for a, b in itertools.combinations(sets, 2) if a | b]
    return (float(np.mean(k)) if k else np.nan), (float(np.mean(jac)) if jac else np.nan)


def collect(root: str) -> pd.DataFrame:
    rows = []
    for name, labels in SPECS.items():
        path = ROOT / "experiments" / f"{name}.yaml"
        if not path.exists():
            continue
        for rec in load_results(load_spec(path), root):
            ds, var = rec["id"].split("/", 1)
            seed = None
            if "_s" in var and var.rsplit("_s", 1)[1].isdigit():
                var, seed = var.rsplit("_s", 1)
            kind = rec["config"]["task"]["kind"]
            lit, stab = _describe(rec)
            label = "readable" if var in ("readable", "off.none") else labels.get(var)
            if label is None and var in ("add.none", "replace.none", "off.grow3", "off.grow3_cross2"):
                continue  # the same studies as in E27 / E29
            rows.append(
                {
                    "spec": name,
                    "dataset": ds,
                    "variant": label,
                    "seed": seed,
                    "metric": PRIM[kind],
                    "value": rec["metrics"].get(PRIM[kind], np.nan),
                    "literals": lit,
                    "stability": stab,
                }
            )
    return pd.DataFrame(rows)


def table(df: pd.DataFrame) -> pd.DataFrame:
    ref = df[df.variant == "readable"].groupby("dataset").agg(ref=("value", "mean"))
    agg = (
        df[df.variant != "readable"]
        .groupby(["dataset", "variant", "metric"])
        .agg(
            value=("value", "mean"),
            seeds=("value", "size"),
            literals=("literals", "mean"),
            stability=("stability", "mean"),
        )
        .reset_index()
        .join(ref, on="dataset")
    )
    base = (
        df[df.variant == "readable"]
        .groupby(["dataset", "metric"])
        .agg(
            value=("value", "mean"),
            seeds=("value", "size"),
            literals=("literals", "mean"),
            stability=("stability", "mean"),
        )
    )
    base = base.reset_index().assign(variant="readable").join(ref, on="dataset")
    out = pd.concat([base, agg], ignore_index=True)
    sign = np.where(out.metric == "pr_auc", 1.0, -1.0)
    out["gain_%"] = 100 * sign * (out.value - out.ref) / out.ref
    return out


def comparators() -> pd.DataFrame:
    e19 = pd.read_csv(DOCS / "E19_baseline_tuning_summary.csv")
    return e19[e19.model.isin(COMPARATORS)].pivot(index="dataset", columns="model", values="value")


HOLDOUT_COMPARATORS = {
    "lasso": "raw_lasso_tuned",
    "RuleFit": "raw_rulefit_tuned",
    "EBM": "raw_ebm_full",
    "LightGBM": "raw_lightgbm_tuned",
    "XGBoost": "raw_xgboost_tuned",
}


def holdout(root: str) -> list[str]:
    """E30 on the hold-out: the readable set-up and the combination chosen in development, run in one environment,
    next to the comparison models' E12 hold-out values (tuned in E19; EBM with interpret's defaults)."""
    import json

    path = ROOT / "experiments" / "E30_combined_confirmation.yaml"
    if not path.exists():
        return []
    spec = load_spec(path)
    picks = spec["chosen_in_development"]
    recs = load_results(spec, root)
    if not recs:
        return []
    val: dict = {}
    for r in recs:
        ds, var = r["id"].split("/", 1)
        var = var.rsplit("_s", 1)[0] if "_s" in var and var.rsplit("_s", 1)[1].isdigit() else var
        m = PRIM[r["config"]["task"]["kind"]]
        val.setdefault((ds, var), []).append(r["metrics"].get(m, np.nan))
    e12 = Path(root) / "E12_confirmation" / "confirmation"
    lines = [
        "## On the hold-out (E30, run once)",
        "",
        "The combination chosen per task in development (E30), run once on the hold-out next to the readable set-up "
        "in the same environment, and the comparison models' E12 hold-out values (gap: + = the chosen combination "
        "better).",
        "",
        "| task | metric | chosen in development | readable | chosen | gain | "
        + " | ".join(HOLDOUT_COMPARATORS)
        + " |",
        "|---|---|---|---|---|---|" + "---|" * len(HOLDOUT_COMPARATORS),
    ]
    for ds in TASKS:
        if (ds, "off.none") not in val:
            continue
        pick = picks[ds]
        metric = next(PRIM[r["config"]["task"]["kind"]] for r in recs if r["id"].startswith(ds + "/"))
        ref = float(np.mean(val[(ds, "off.none")]))
        ch = float(np.mean(val.get((ds, pick), [np.nan])))
        sign = 1.0 if metric == "pr_auc" else -1.0
        cells = []
        for name in HOLDOUT_COMPARATORS.values():
            f = e12 / ds / f"{name}.json"
            if f.exists():
                v = json.loads(f.read_text())["metrics"].get(metric, np.nan)
                cells.append(f"{v:.4f} ({100 * sign * (ch - v) / v:+.1f} %)")
            else:
                cells.append("")
        gain = "" if pick == "off.none" else f"{100 * sign * (ch - ref) / ref:+.1f} %"
        lines.append(f"| {ds} | {metric} | {pick} | {ref:.4f} | {ch:.4f} | {gain} | " + " | ".join(cells) + " |")
    return lines + [""]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default="results")
    a = ap.parse_args()
    df = collect(a.root)
    t = table(df)
    comp = comparators()
    t.to_csv(DOCS / "METHOD_PILOTS.csv", index=False)
    order = ["readable"] + [v for labels in SPECS.values() for v in labels.values()]
    lines = [
        "# Method pilots E27-E30 (development splits)",
        "",
        __doc__.split("\n\n    python")[0].strip(),
        "",
        "## Best change per task",
        "",
        "| task | metric | readable | best change | value | gain | literals (readable → best) "
        "| stability (readable → best) |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for ds in TASKS:
        g = t[t.dataset == ds]
        if g.empty or not (g.variant == "readable").any():
            continue
        r = g[g.variant == "readable"].iloc[0]
        b = g[g.variant != "readable"].sort_values("gain_%", ascending=False)
        if b.empty:
            continue
        b = b.iloc[0]
        lines.append(
            f"| {ds} | {r.metric} | {r.value:.4f} | {b.variant} | {b.value:.4f} | {b['gain_%']:+.1f} % | "
            f"{r.literals:.1f} → {b.literals:.1f} | {r.stability:.2f} → {b.stability:.2f} |"
        )
    lines += ["", "## Every change, gain over the readable set-up (%)", ""]
    cols = [c for c in order if c in set(t.variant) and c != "readable"]
    lines += ["| task | " + " | ".join(cols) + " |", "|---|" + "---|" * len(cols)]
    for ds in TASKS:
        g = t[t.dataset == ds].set_index("variant")
        if g.empty:
            continue
        cells = [f"{g.loc[c, 'gain_%']:+.1f}" if c in g.index else "" for c in cols]
        lines.append(f"| {ds} | " + " | ".join(cells) + " |")
    lines += [
        "",
        "## Against the comparison models (development values; tuned in E19, possibly in another environment)",
        "",
        "| task | metric | readable | best change | " + " | ".join(COMPARATORS) + " |",
        "|---|---|---|---|" + "---|" * len(COMPARATORS),
    ]
    for ds in TASKS:
        g = t[t.dataset == ds]
        if g.empty or not (g.variant == "readable").any() or (g.variant == "readable").all():
            continue
        r = g[g.variant == "readable"].iloc[0]
        b = g[g.variant != "readable"].sort_values("gain_%", ascending=False).iloc[0]
        cells = [
            f"{comp.loc[ds, c]:.4f}" if ds in comp.index and pd.notna(comp.loc[ds].get(c)) else "" for c in COMPARATORS
        ]
        lines.append(f"| {ds} | {r.metric} | {r.value:.4f} | {b.value:.4f} | " + " | ".join(cells) + " |")
    lines += [
        "",
        "## All values",
        "",
        "| task | variant | value | seeds | literals | stability | gain |",
        "|---|---|---|---|---|---|---|",
    ]
    for ds in TASKS:
        g = t[t.dataset == ds].copy()
        g["o"] = g.variant.map({v: i for i, v in enumerate(order)})
        for _, x in g.sort_values("o").iterrows():
            stab = "" if pd.isna(x.stability) else f"{x.stability:.2f}"
            lit = "" if pd.isna(x.literals) else f"{x.literals:.1f}"
            lines.append(f"| {ds} | {x.variant} | {x.value:.4f} | {x.seeds} | {lit} | {stab} | {x['gain_%']:+.1f} % |")
    hold = holdout(a.root)
    if hold:
        at = lines.index("## Every change, gain over the readable set-up (%)")
        lines[at:at] = hold
    out = DOCS / "METHOD_PILOTS.md"
    out.write_text("\n".join(lines) + "\n")
    print(out)


if __name__ == "__main__":
    main()
