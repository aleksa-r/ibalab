"""Study 2 report: do the statements transfer? Per target-task the six set-ups on the hold-out, their distance to
the target's own recipe (L0), the paired tests, the statement overlap, the rolling windows, and the pre-registered
counts (docs/STUDY2_TRANSFER.md, §5).

    python scripts/transfer_report.py --root results

writes docs/results/STUDY2_transfer.{md,csv} (one row per target-task and set-up), STUDY2_rolling.{md,csv} (the
three hold-out windows) and STUDY2_summary.{md,csv} (k of n, losses per level, near against far, overlap).
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))
from make_transfer import PAIRS  # noqa: E402

from ibalab.evaluation import HIGHER_IS_BETTER  # noqa: E402
from ibalab.experiments import load_spec, paired, summarise  # noqa: E402
from ibalab.features import transform_of  # noqa: E402

X = 10.0  # pre-registered tolerance, % of L0's primary metric
NEAR = {f"smd_machine-1-{i}" for i in range(2, 9)}
NO_EVENTS = {"smd_machine-1-7", "smd_machine-2-8", "smd_machine-3-4", "smd_machine-3-5"}  # PR-AUC undefined
FEW_EVENTS = {"smd_machine-1-8", "smd_machine-2-3", "smd_machine-2-9", "smd_machine-3-7", "smd_machine-3-2"}
LEVELS = ["L0", "L1", "L2", "L3", "default", "linear"]
NAMES = {
    "L0": "L0 own recipe",
    "L1": "L1 frozen",
    "L2": "L2 refit",
    "L3": "L3 tuned",
    "default": "default IBA",
    "linear": "linear",
}


# ----------------------------------------------------------------------------- statements as sets
def literal_set(formula: dict | None) -> set[tuple]:
    """Literals as (variable, transformation, polarity), regardless of group."""
    out = set()
    for f in (formula or {}).values():
        for pol, key in ((True, "asserted"), (False, "negated")):
            for col in f.get(key, []):
                tf = transform_of(col)
                base = col.rsplit("__", 1)[0] if tf != "raw" else col
                out.add((base, tf, pol))
    return out


def statement_set(formula: dict | None) -> set[frozenset]:
    """Statements as sets of literals; two statements are equal only if their literal sets are."""
    return {frozenset(literal_set({g: f})) for g, f in (formula or {}).items() if f.get("asserted") or f.get("negated")}


def jaccard(a: set, b: set) -> float:
    return len(a & b) / len(a | b) if (a | b) else float("nan")


def level_of(variant: str) -> tuple[str, str]:
    """Level and source suffix ('' unless the target has several sources)."""
    for lvl, prefix in (("L1", "L1_frozen"), ("L2", "L2_refit")):
        if variant.startswith(prefix):
            return lvl, variant[len(prefix) :].lstrip("_")
    return {"L0_recipe": "L0", "L3_tuned": "L3", "default_iba": "default", "raw_linear": "linear"}[variant], ""


def source_of(group: str, dataset: str, suffix: str) -> str:
    if suffix:
        return f"skab_{suffix}"
    return next(s["id"] for s, ts in PAIRS[group] if any(t["id"] == dataset for t in ts))


def worse_pct(value: float, ref: float, hi: bool) -> float:
    """How much worse than the reference, in % of the reference (positive = worse)."""
    if not np.isfinite(value) or not np.isfinite(ref) or ref == 0:
        return float("nan")
    return 100 * ((ref - value) / ref if hi else (value - ref) / ref)


def fmt(x: float, nd: int = 3) -> str:
    return "" if x is None or not np.isfinite(x) else f"{x:.{nd}f}"


def signed(x: float) -> str:
    return "" if not np.isfinite(x) else f"{x:+.1f} %"


# ----------------------------------------------------------------------------- confirmation
def confirmation_rows(group: str, root: str, sources: dict[str, dict]) -> list[dict]:
    spec = load_spec(ROOT / "experiments" / f"{group}_confirmation.yaml")
    df = summarise(spec, root)
    pt = paired(df, "L0_recipe").set_index(["dataset", "variant"]) if not df.empty else pd.DataFrame()
    rows = []
    for ds, g in df.groupby("dataset", sort=False):
        prim = g["primary"].iloc[0]
        hi = prim in HIGHER_IS_BETTER
        l0 = g[g.variant == "L0_recipe"].iloc[0]
        l0_lits, l0_stmts = (
            literal_set(l0["_splits"][-1].get("formula_dict")),
            statement_set(l0["_splits"][-1].get("formula_dict")),
        )
        for _, r in g.iterrows():
            lvl, suffix = level_of(r.variant)
            last = r["_splits"][-1]
            row = {
                "group": group.split("_", 1)[1],
                "dataset": ds,
                "task": r.task,
                "primary": prim,
                "variant": r.variant,
                "level": lvl,
                "source": source_of(group, ds, suffix) if lvl in ("L1", "L2") else "",
                "value": r.value,
                "L0": l0.value,
                "worse_%": worse_pct(r.value, l0.value, hi),
                "literals": last.get("n_literals", np.nan),
                "near_far": ("near" if ds in NEAR else "far") if ds.startswith("smd_") else "",
                "flag": "no events" if ds in NO_EVENTS else ("few events" if ds in FEW_EVENTS else ""),
            }
            row["within_X"] = bool(np.isfinite(row["worse_%"]) and row["worse_%"] <= X)
            if (ds, r.variant) in pt.index:
                p = pt.loc[(ds, r.variant)]
                row.update(
                    {
                        "n": int(p["n"]),
                        "mean_loss_diff": p["mean_loss_diff"],
                        "loss_diff_%": p["rel_diff_%"],
                        "ci_low": p["ci_low"],
                        "ci_high": p["ci_high"],
                        "dm_p": p["dm_p"],
                        "sig_worse": bool(p["ci_low"] > 0),
                        "sig_better": bool(p["ci_high"] < 0),
                    }
                )
            if lvl in ("L1", "L2"):
                carried = last.get("formula_dict")
                src = sources[row["source"]]
                row.update(
                    {
                        "source_literals": len(literal_set(src["formula_dict"])),
                        "carried_literals": len(literal_set(carried)),
                        "jaccard_literals": jaccard(literal_set(carried), l0_lits),
                        "jaccard_statements": jaccard(statement_set(carried), l0_stmts),
                        "shared_literals": len(literal_set(carried) & l0_lits),
                    }
                )
                row["dropped_literals"] = row["source_literals"] - row["carried_literals"]
            if lvl == "L1":
                row["unused_weights"] = len(last.get("unused_weights") or [])
                row["unweighted"] = len(last.get("unweighted") or [])
            rows.append(row)
    return rows


def group_tables(rows: pd.DataFrame, group: str) -> list[str]:
    g = rows[rows.group == group]
    lines = [f"## {group}", ""]
    prim = g["primary"].iloc[0]
    hi = prim in HIGHER_IS_BETTER
    lines += [
        f"Primary metric {prim} ({'higher' if hi else 'lower'} is better). Each cell: the set-up's value on the "
        f"target's hold-out and, in brackets, how much worse than L0 in % of L0 (negative = better). **Bold** = within "
        f"{X:.0f} % "
        "of L0 (the pre-registered rule); `*` = significantly worse than L0 (the 95 % block-bootstrap interval of the "
        "loss difference lies above zero), `†` = significantly better. For anomaly tasks the paired tests are on the "
        "log loss (PR-AUC has no pointwise form), so a mark can disagree with the PR-AUC.",
        "",
    ]
    sources = sorted({s for s in g.source if s})
    carried = g[g.level.isin(["L1", "L2"])]
    multi = carried.groupby("dataset")["source"].nunique().max() > 1  # a target with two sources (SKAB other)
    cols = (
        ["L0"] + [f"{lvl} ({s.split('_', 1)[1]})" for lvl in ("L1", "L2") for s in sources]
        if multi
        else ["L0", "L1", "L2"]
    )
    cols += ["L3", "default", "linear"]
    lines += ["| target | " + " | ".join(cols) + " |", "|---|" + "---|" * len(cols)]
    for ds, d in g.groupby("dataset", sort=False):
        cells = []
        for c in cols:
            lvl = c.split(" ")[0]
            if multi and lvl in ("L1", "L2"):
                src = "skab_" + c.split("(")[1].rstrip(")")
                r = d[(d.level == lvl) & (d.source == src)]
            else:
                r = d[d.level == lvl]
            if r.empty:
                cells.append("")
                continue
            r = r.iloc[0]
            mark = "*" if r.get("sig_worse") is True else ("†" if r.get("sig_better") is True else "")
            if not np.isfinite(r.value):  # no PR-AUC without an anomalous row; the log-loss test still has a mark
                cells.append(f"–{mark}")
                continue
            cell = fmt(r.value) if lvl == "L0" else f"{fmt(r.value)} ({signed(r['worse_%'])}){mark}"
            cells.append(f"**{cell}**" if lvl != "L0" and r.within_X else cell)
        flag = f" ({d['flag'].iloc[0]})" if d["flag"].iloc[0] else ""
        lines.append(f"| {ds}{flag} | " + " | ".join(cells) + " |")
    lines += [
        "",
        "**Statement overlap** between the carried statements (as they are on the target) and the target's own "
        "L0 statements: literals (variable, transformation, polarity) and whole statements; *carried / source* = the "
        "source's literals that exist on the target; *unused weights* = source statements that lost every literal.",
        "",
    ]
    lines += [
        "| target | source | literals carried / source | shared with L0 | L0 literals | Jaccard literals | "
        "Jaccard statements | unused weights |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for ds, d in g.groupby("dataset", sort=False):
        l0 = d[d.level == "L0"].iloc[0]
        for _, r in d[d.level == "L1"].iterrows():
            lines.append(
                f"| {ds} | {r.source} | {int(r.carried_literals)} / {int(r.source_literals)} | "
                f"{int(r.shared_literals)} | {int(l0.literals)} | {fmt(r.jaccard_literals, 2)} | "
                f"{fmt(r.jaccard_statements, 2)} | {int(r.unused_weights)} |"
            )
    lines.append("")
    return lines


# ----------------------------------------------------------------------------- rolling
def rolling_rows(group: str, root: str) -> list[dict]:
    spec = load_spec(ROOT / "experiments" / f"{group}_rolling.yaml")
    df = summarise(spec, root)
    rows = []
    for _, r in df.iterrows():
        for i, sm in enumerate(r["_split_metrics"]):
            empty = sm.get("base_rate") is not None and sm["base_rate"] in (0, 1)
            rows.append(
                {
                    "group": group.split("_", 1)[1],
                    "dataset": r.dataset,
                    "variant": r.variant,
                    "level": level_of(r.variant)[0],
                    "primary": r.primary,
                    "window": i + 1,
                    "value": np.nan if empty else sm.get(r.primary, np.nan),
                }
            )
    return rows


def rolling_report(w: pd.DataFrame) -> tuple[list[str], pd.DataFrame]:
    lines = [
        "# Study 2: the three hold-out windows",
        "",
        "Written by `scripts/transfer_report.py`. The hold-out of each target cut into three consecutive windows, each "
        f"trained on everything before it. *within {X:.0f} %* counts the windows in which the set-up is within "
        f"{X:.0f} % of L0's primary metric in that window; *beats default* and *beats linear* the windows in which it "
        "is better than the default IBA model and the linear model. A window without an anomalous (or a frosty) row "
        "says nothing about a classifier and "
        "is left blank.",
        "",
    ]
    out = []
    for (group, ds), g in w.groupby(["group", "dataset"], sort=False):
        prim = g["primary"].iloc[0]
        hi = prim in HIGHER_IS_BETTER
        piv = g.pivot(index="variant", columns="window", values="value")  # keeps set-ups with no defined window
        piv = piv.reindex(piv.index.union(["L0_recipe", "default_iba", "raw_linear"]))
        better = (lambda a, b: a > b) if hi else (lambda a, b: a < b)
        l0 = piv.loc["L0_recipe"]
        default, linear = piv.loc["default_iba"], piv.loc["raw_linear"]
        lines += [
            f"## {ds} ({group}) — {prim} ({'higher' if hi else 'lower'} is better)",
            "",
            "| set-up | "
            + " | ".join(f"window {c}" for c in piv.columns)
            + f" | mean | sd | within {X:.0f} % of L0 | beats default | beats linear |",
            "|---|" + "---|" * (len(piv.columns) + 5),
        ]
        for v in piv.index:
            vals = piv.loc[v]
            k = int((vals.notna() & l0.notna()).sum())
            within = int(sum(worse_pct(a, b, hi) <= X for a, b in zip(vals, l0) if np.isfinite(a) and np.isfinite(b)))
            n_def = int(better(vals, default).sum())
            n_lin = int(better(vals, linear).sum())
            lines.append(
                f"| {v} | "
                + " | ".join(fmt(x, 4) for x in vals)
                + f" | {fmt(vals.mean(), 4)} | {fmt(vals.std(), 4)} | "
                + ("" if v == "L0_recipe" else f"{within}/{k}")
                + " | "
                + ("" if v == "default_iba" else f"{n_def}/{k}")
                + " | "
                + ("" if v == "raw_linear" else f"{n_lin}/{k}")
                + " |"
            )
            out.append(
                {
                    "group": group,
                    "dataset": ds,
                    "variant": v,
                    "level": level_of(v)[0],
                    "primary": prim,
                    "mean": vals.mean(),
                    "sd": vals.std(),
                    "windows": k,
                    "within_X": within if v != "L0_recipe" else np.nan,
                    "beats_default": n_def if v != "default_iba" else np.nan,
                    "beats_linear": n_lin if v != "raw_linear" else np.nan,
                    **{f"window_{c}": vals[c] for c in piv.columns},
                }
            )
        lines.append("")
    return lines, pd.DataFrame(out)


def _count(g: pd.DataFrame, hi_of: pd.Series, level: str, what: str) -> int:
    """Target-tasks on which the level is within X of L0, not significantly worse, or better than another set-up.
    A target with several sources counts once, by its better source."""
    d = g[g.level == level]
    if what == "within":  # per transfer
        return int(d["within_X"].sum())
    if what == "not_sig_worse":  # per transfer
        return int((~d["sig_worse"].fillna(False).astype(bool)).sum())
    other = g[g.level == what].set_index("dataset")["value"]
    hits = 0
    for ds, dd in d.groupby("dataset"):
        v = dd["value"].max() if hi_of[ds] else dd["value"].min()
        o = other.get(ds, np.nan)
        if np.isfinite(v) and np.isfinite(o):
            hits += int(v > o) if hi_of[ds] else int(v < o)
    return hits


# ----------------------------------------------------------------------------- summary
def summary(rows: pd.DataFrame, roll: pd.DataFrame) -> tuple[list[str], pd.DataFrame]:
    scored = rows[rows["worse_%"].notna() | (rows.level == "L0")]  # drops the targets whose PR-AUC is undefined
    scored = scored[scored.dataset.isin(set(scored[(scored.level == "L0") & scored["value"].notna()]["dataset"]))]
    lines = [
        "# Study 2: summary of the transfer",
        "",
        f"Written by `scripts/transfer_report.py` from the confirmation and rolling results (pre-registered rules in "
        f"docs/STUDY2_TRANSFER.md §5; X = {X:.0f} %). *n* = transfers (source → target-task) with a defined primary "
        "metric on the hold-out; the four SMD targets without an anomalous hold-out row are excluded, as "
        "pre-registered. "
        "The L3, default and linear columns are per target-task (a target with two sources counts once; *targets*).",
        "",
        "## k of n: how often a level is within X of the target's own recipe (L0)",
        "",
        f"| group | n (targets) | L1 within {X:.0f} % | L2 within {X:.0f} % | L3 within {X:.0f} % | "
        "L1 not sig. worse | "
        "L2 not sig. worse | L1 beats default | L2 beats default | L1 beats linear | L2 beats linear | "
        "L1 windows within | L2 windows within |",
        "|---|---|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    out = []
    groups = list(dict.fromkeys(rows.group)) + ["all"]
    for grp in groups:
        g = scored if grp == "all" else scored[scored.group == grp]
        defined = set(g[(g.level == "L0") & g["value"].notna()]["dataset"])  # targets with a defined primary metric
        g = g[g.dataset.isin(defined)]
        n_targets = len(defined)
        n = len(g[g.level == "L2"])  # transfers: a target with two sources counts twice
        if n == 0:
            continue
        rec = {"group": grp, "n": n, "n_targets": n_targets}
        hi_of = g.groupby("dataset")["primary"].first().map(lambda p: p in HIGHER_IS_BETTER)
        for lvl in ("L1", "L2", "L3"):
            rec[f"{lvl}_within"] = _count(g, hi_of, lvl, "within")
        for lvl in ("L1", "L2"):
            rec[f"{lvl}_not_sig_worse"] = _count(g, hi_of, lvl, "not_sig_worse")
            rec[f"{lvl}_beats_default"] = _count(g, hi_of, lvl, "default")
            rec[f"{lvl}_beats_linear"] = _count(g, hi_of, lvl, "linear")
            rr = roll if grp == "all" else roll[roll.group == grp]
            rr = rr[rr.level == lvl]
            rec[f"{lvl}_windows_within"] = f"{int(rr['within_X'].sum())}/{int(rr['windows'].sum())}" if len(rr) else ""
        out.append(rec)
        lines.append(
            f"| {grp} | {n} ({n_targets}) | {rec['L1_within']} | {rec['L2_within']} | {rec['L3_within']} | "
            f"{rec['L1_not_sig_worse']} | {rec['L2_not_sig_worse']} | {rec['L1_beats_default']} | "
            f"{rec['L2_beats_default']} | {rec['L1_beats_linear']} | "
            f"{rec['L2_beats_linear']} | {rec['L1_windows_within']} | {rec['L2_windows_within']} |"
        )
    lines += [
        "",
        "## Loss at each level: how much worse than L0, in % of L0 (median [min, max] over target-tasks)",
        "",
        "| group | " + " | ".join(NAMES[lvl] for lvl in LEVELS[1:]) + " |",
        "|---|" + "---|" * (len(LEVELS) - 1),
    ]
    for grp in groups:
        g = scored if grp == "all" else scored[scored.group == grp]
        cells = []
        for lvl in LEVELS[1:]:
            d = g[g.level == lvl]["worse_%"].dropna()
            cells.append(f"{d.median():+.1f} [{d.min():+.1f}, {d.max():+.1f}]" if len(d) else "")
        lines.append(f"| {grp} | " + " | ".join(cells) + " |")
    lines += [
        "",
        "## The primary metric itself: median over target-tasks, and the median absolute difference to L0",
        "",
        "A relative difference is unstable when L0 is near zero (PR-AUC on servers), so the metric and the absolute "
        "difference are given too.",
        "",
        "| group | metric | " + " | ".join(NAMES[lvl] for lvl in LEVELS) + " |",
        "|---|---|" + "---|" * len(LEVELS),
    ]
    by_metric = scored[scored.group != "all"].groupby(["group", "primary"], sort=False)
    for (grp, prim), g in by_metric:
        cells = []
        for lvl in LEVELS:
            d = g[g.level == lvl]
            if lvl == "L0":
                cells.append(f"{d['value'].median():.3f}")
            else:
                diff = (d["value"] - d["L0"]).dropna()
                cells.append(f"{d['value'].median():.3f} ({diff.median():+.3f})" if len(d) else "")
        lines.append(f"| {grp} | {prim} | " + " | ".join(cells) + " |")
    near = scored[(scored.group == "servers") & (scored.near_far == "near")]
    far = scored[(scored.group == "servers") & (scored.near_far == "far")]
    if len(near) and len(far):
        lines += [
            "",
            "## Servers: near (machine-1-x) against far (machine-2-x, 3-x) targets",
            "",
            "| level | near: n, median worse % | far: n, median worse % | Mann–Whitney U p |",
            "|---|---|---|---|",
        ]
        for lvl in ("L1", "L2"):
            a, b = near[near.level == lvl]["worse_%"].dropna(), far[far.level == lvl]["worse_%"].dropna()
            p = stats.mannwhitneyu(a, b, alternative="two-sided").pvalue if len(a) and len(b) else np.nan
            lines.append(
                f"| {NAMES[lvl]} | {len(a)}, {a.median():+.1f} % | {len(b)}, {b.median():+.1f} % | {fmt(p, 3)} |"
            )
    lines += [
        "",
        "## Statement overlap with the target's own statements (median [min, max])",
        "",
        "| group | literals carried / source | Jaccard literals | Jaccard statements | "
        "unused weights (targets with ≥ 1) |",
        "|---|---|---|---|---|",
    ]
    for grp in groups:
        g = rows if grp == "all" else rows[rows.group == grp]
        d = g[g.level == "L1"]
        if d.empty:
            continue
        lines.append(
            f"| {grp} | {int(d.carried_literals.sum())} / {int(d.source_literals.sum())} | "
            f"{d.jaccard_literals.median():.2f} [{d.jaccard_literals.min():.2f}, {d.jaccard_literals.max():.2f}] | "
            f"{d.jaccard_statements.median():.2f} [{d.jaccard_statements.min():.2f}, "
            f"{d.jaccard_statements.max():.2f}] | "
            f"{int((d.unused_weights > 0).sum())} of {len(d)} |"
        )
    lines.append("")
    return lines, pd.DataFrame(out)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default="results")
    ap.add_argument("--groups", nargs="*", default=list(PAIRS))
    a = ap.parse_args()
    out = ROOT / "docs" / "results"
    sources = {}
    for p in (Path(a.root) / "T0_transfer_sources" / "confirmation").glob("*/recipe.json"):
        sources[p.parent.name] = json.loads(p.read_text())["splits"][-1]
    rows = pd.DataFrame([r for g in a.groups for r in confirmation_rows(g, a.root, sources)])
    rows.to_csv(out / "STUDY2_transfer.csv", index=False)
    lines = [
        "# Study 2: the six set-ups on each target's hold-out",
        "",
        "Written by `scripts/transfer_report.py` from the T1–T4 confirmation results (protocol: "
        "docs/STUDY2_TRANSFER.md). L0 = the fixed recipe on the target; L1 = the source's statements and weights "
        "frozen; "
        "L2 = the source's statements, weights refitted; L3 = the best of a small grid on the target's development "
        "splits; default IBA and linear as in Study 1. Paired tests: moving-block bootstrap (block 24) and "
        "Diebold–Mariano on the pointwise loss (squared error, "
        "log loss) against L0 on identical rows.",
        "",
    ]
    for g in a.groups:
        lines += group_tables(rows, g.split("_", 1)[1])
    (out / "STUDY2_transfer.md").write_text("\n".join(lines))
    w = pd.DataFrame([r for g in a.groups for r in rolling_rows(g, a.root)])
    rl, roll = rolling_report(w)
    (out / "STUDY2_rolling.md").write_text("\n".join(rl))
    roll.to_csv(out / "STUDY2_rolling.csv", index=False)
    sl, summ = summary(rows, roll)
    (out / "STUDY2_summary.md").write_text("\n".join(sl))
    summ.to_csv(out / "STUDY2_summary.csv", index=False)
    print("\n".join(sl))


if __name__ == "__main__":
    main()
