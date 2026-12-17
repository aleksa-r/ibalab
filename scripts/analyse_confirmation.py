"""The confirmation analysis of expansion/analysis.yaml, on E37's hold-out results.

    python scripts/analyse_confirmation.py HOLDOUT_DIR SELECTION_DIR CHOSEN_JSON PREPARED_DIR CARRY_DIR OUT_DIR

Writes OUT_DIR/scores.csv (one row per task and model), gaps.csv (IBA's gap to each comparison per task),
tests.json (every number the plan asks for) and prints a summary.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

PRIMARY = {
    "regression": "rmse",
    "binary": "log_loss",
    "anomaly": "pr_auc",
    "multiclass": "log_loss",
    "multilabel": "log_loss",
}
SEED = 712279371
COMPARISONS = ["lasso", "ebm", "lightgbm", "linear", "tree", "rulefit", "xgboost", "default_iba"]
PRIMARY_COMPARISONS = ["lasso", "ebm", "lightgbm"]
INTERPRETABLE = ["linear", "lasso", "tree", "rulefit", "ebm"]
ROPE = 1.0  # %
NEMENYI_Q05 = {2: 1.960, 3: 2.343, 4: 2.569, 5: 2.728, 6: 2.850, 7: 2.949, 8: 3.031, 9: 3.102, 10: 3.164}


def gap(iba: float, other: float, kind: str) -> float:
    if not (np.isfinite(iba) and np.isfinite(other)) or other == 0:
        return np.nan
    return 100 * ((iba - other) / abs(other) if kind == "anomaly" else (other - iba) / abs(other))


def load(dir_: Path) -> pd.DataFrame:
    rows = []
    for p in dir_.glob("*/*.json"):
        j = json.loads(p.read_text())
        t, v = j["id"].split("/", 1)
        kind = j["config"]["task"]["kind"]
        lits = [
            s.get("n_literals") for s in j.get("splits", []) if isinstance(s, dict) and s.get("n_literals") is not None
        ]
        rows.append(
            {
                "task": t,
                "variant": v,
                "family": "carry_over" if v.startswith("carry_over") else v.split(".")[0],
                "kind": kind,
                "score": j["metrics"].get(PRIMARY[kind], np.nan),
                "literals": float(np.mean(lits)) if lits else np.nan,
                "seconds": j.get("seconds", np.nan),
            }
        )
    return pd.DataFrame(rows)


def bayes_signed_rank(z: np.ndarray, rope: float, n_samples: int = 50_000, seed: int = SEED) -> dict:
    """Bayesian signed-rank test (Benavoli et al. 2017): Dirichlet process weights with one pseudo-observation at
    zero; probabilities that the mean of a pair of differences lies below -rope, inside the rope, above +rope."""
    z = np.concatenate([[0.0], z[np.isfinite(z)]])
    n = len(z)
    s = (z[:, None] + z[None, :]) / 2
    left, right = (s < -rope).astype(float), (s > rope).astype(float)
    rng = np.random.default_rng(seed)
    out = np.zeros(3)
    for chunk in np.array_split(np.arange(n_samples), 10):
        w = rng.dirichlet(np.ones(n), size=len(chunk))
        pl = np.einsum("bi,ij,bj->b", w, left, w)
        pr = np.einsum("bi,ij,bj->b", w, right, w)
        pe = 1 - pl - pr
        win = np.argmax(np.stack([pl, pe, pr], 1), 1)
        out += np.bincount(win, minlength=3)
    out /= n_samples
    return {"p_worse": float(out[0]), "p_equivalent": float(out[1]), "p_better": float(out[2])}


def bootstrap_median(z: np.ndarray, n: int = 10_000, seed: int = SEED) -> tuple[float, float]:
    z = z[np.isfinite(z)]
    rng = np.random.default_rng(seed)
    med = np.median(rng.choice(z, size=(n, len(z)), replace=True), axis=1)
    return float(np.percentile(med, 2.5)), float(np.percentile(med, 97.5))


def holm(p: dict[str, float]) -> dict[str, float]:
    order = sorted(p, key=p.get)
    m, adj, running = len(order), {}, 0.0
    for i, k in enumerate(order):
        running = max(running, min(1.0, (m - i) * p[k]))
        adj[k] = running
    return adj


def main() -> None:
    hold_dir, sel_dir, chosen_json, prepared, carry_dir, out = map(Path, sys.argv[1:])
    out.mkdir(parents=True, exist_ok=True)
    meta = {p.stem: json.loads(p.read_text()) for p in prepared.glob("*.json")}
    hold = load(hold_dir)
    hold = hold[hold.task.map(lambda t: meta.get(t, {}).get("pool") == "confirmation")]
    carry = load(carry_dir) if carry_dir.exists() else pd.DataFrame()
    sel = load(sel_dir)
    sel["key"] = np.where(sel.kind.eq("anomaly"), -sel.score, sel.score)
    chosen = json.loads(chosen_json.read_text())

    # amendment 9: best interpretable / best of all, chosen on development splits, scored on the hold-out
    extra = []
    for t, ch in chosen.items():
        if meta.get(t, {}).get("pool") != "confirmation":
            continue
        dev = {f: sel[(sel.task == t) & (sel.variant == v)].key.iloc[0] for f, v in ch.items() if f in COMPARISONS}
        h = hold[hold.task == t].set_index("family").score
        for name, fams in (("best_interpretable", INTERPRETABLE), ("best_of_all", COMPARISONS[:-1])):
            cand = {f: dev[f] for f in fams if f in dev and np.isfinite(dev[f])}
            if cand:
                f = min(cand, key=cand.get)
                extra.append({"task": t, "family": name, "chosen_family": f, "score": h.get(f, np.nan)})
    extra = pd.DataFrame(extra)

    wide = hold.pivot_table(index="task", columns="family", values="score", aggfunc="first")
    for name in ("best_interpretable", "best_of_all"):
        wide[name] = extra[extra.family == name].set_index("task").score
    if len(carry):
        wide["carry_over"] = carry.set_index("task").score
    kinds = hold.groupby("task").kind.first()
    wide.to_csv(out / "scores.csv")

    comps = COMPARISONS + ["best_interpretable", "best_of_all"] + (["carry_over"] if len(carry) else [])
    gaps = pd.DataFrame(
        {
            c: [gap(wide.at[t, "iba"], wide.at[t, c], kinds[t]) if c in wide else np.nan for t in wide.index]
            for c in comps
        },
        index=wide.index,
    )
    gaps["kind"] = kinds
    gaps["stratum"] = [meta[t].get("stratum") for t in gaps.index]
    gaps["domain"] = [meta[t].get("domain") for t in gaps.index]
    gaps["iba_literals"] = hold[hold.family == "iba"].set_index("task").literals
    gaps.to_csv(out / "gaps.csv")

    res: dict = {"n_tasks": int(len(wide)), "missing": {c: int(gaps[c].isna().sum()) for c in comps}}
    p_raw = {}
    for c in comps:
        z = gaps[c].to_numpy(float)
        zz = z[np.isfinite(z)]
        lo, hi = bootstrap_median(zz) if len(zz) > 1 else (np.nan, np.nan)
        r = {
            "n": int(len(zz)),
            "median_gap_pct": float(np.median(zz)) if len(zz) else np.nan,
            "median_ci95": [lo, hi],
            "iba_better": int((zz > 0).sum()),
            "iba_worse": int((zz < 0).sum()),
        }
        if len(zz) >= 5:
            w = stats.wilcoxon(zz[zz != 0], alternative="two-sided")
            r["wilcoxon_p"] = float(w.pvalue)
            r["bayes"] = bayes_signed_rank(zz, ROPE)
            med = gaps.loc[gaps.domain == "medical", c].to_numpy(float)
            med = med[np.isfinite(med)]
            if len(med) >= 5:
                r["bayes_medical"] = bayes_signed_rank(med, ROPE)
                r["median_gap_medical_pct"] = float(np.median(med))
        if c in PRIMARY_COMPARISONS:
            p_raw[c] = r["wilcoxon_p"]
        res[c] = r
    for c, p in holm(p_raw).items():
        res[c]["wilcoxon_p_holm"] = p

    models = ["iba"] + COMPARISONS
    full = wide[models].dropna()
    sign = np.where(kinds[full.index].eq("anomaly").to_numpy()[:, None], -1, 1)
    ranks = stats.rankdata(full.to_numpy() * sign, axis=1)
    fr = stats.friedmanchisquare(*[ranks[:, i] for i in range(ranks.shape[1])])
    k, n = ranks.shape[1], ranks.shape[0]
    res["friedman"] = {
        "n_tasks": int(n),
        "p": float(fr.pvalue),
        "mean_rank": dict(zip(models, ranks.mean(0).round(3).tolist())),
        "nemenyi_cd": float(NEMENYI_Q05[k] * np.sqrt(k * (k + 1) / (6 * n))),
    }
    res["by_stratum"] = {
        s: {c: float(g[c].median()) for c in ["lasso", "ebm", "lightgbm", "best_interpretable"]} | {"n": int(len(g))}
        for s, g in gaps.groupby("stratum")
    }
    res["iba_literals_median"] = float(gaps.iba_literals.median())
    (out / "tests.json").write_text(json.dumps(res, indent=1, default=float))
    print(
        json.dumps(
            {
                c: {
                    k: res[c][k]
                    for k in ("n", "median_gap_pct", "median_ci95", "iba_better", "wilcoxon_p")
                    if k in res[c]
                }
                | {"bayes": res[c].get("bayes"), "holm": res[c].get("wilcoxon_p_holm")}
                for c in comps
            },
            indent=1,
            default=float,
        )
    )
    print("friedman", res["friedman"])


if __name__ == "__main__":
    main()
