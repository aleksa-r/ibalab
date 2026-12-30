"""E41 and E42: the regression that matches the target, on NASA's jet engines (time to event) and Seoul's rental bikes
(counts). Plan, frozen before the first score: docs/results/E41_E44_PLAN.md.

    python scripts/e41_engines.py specs              write the two development specs
    ibalab exp run experiments/E41_engines.yaml experiments/E42_bikes.yaml --jobs 4
    python scripts/e41_engines.py choose [results]   the best setting of each model on the development folds
    ibalab exp run experiments/E41_engines_test.yaml --jobs 4                   once
    python scripts/e41_engines.py report [results]   gaps on the official test engines, resampling engines

The bikes stay on their development folds: E37 has already scored their hold-out.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import yaml

from ibalab.experiments import load_spec, summarise

HORIZON = 125
SPEC, BIKES, TEST = (Path("experiments") / f"{n}.yaml" for n in ("E41_engines", "E42_bikes", "E41_engines_test"))
OUT = Path("docs/results/E41")
# one fixed setting of recipe-v1 (G04: rank scaling, at most sqrt(n) literals, cut points, growth), not a grid of 16
IBA = {
    "transforms.select": "auto",
    "iba.init": "correlation",
    "iba.search": "none",
    "iba.unique_statements": True,
    "iba.search_link": True,
    "iba.max_literals": "sqrt",
    "iba.thresholds": "add",
    "iba.add_statements": -1,
    "iba.add_rule": "folds",
    "iba.cross_groups": 2,
}
AUTO_GROUPS = {"groups.mode": "auto", "groups.k_range": [2, 12], "groups.max_group_size": 8, "iba.stable_ties": True}
CS = (0.1, 1.0, 10.0)
TREES = [
    {"num_leaves": nl, "learning_rate": lr, "n_estimators": n}
    for nl in (7, 31)
    for lr in (0.03, 0.1)
    for n in (200, 600)
]


def variants(family: str, params: dict, recipes: dict[str, list[str]], iba: dict, objective: str | None = None) -> dict:
    """IBA and the plain linear model, each with ridge and with the matching family; lasso; LightGBM."""
    fam = {f"{family}_C{c:g}": {"estimator.family": family, "estimator.params": {"C": c, **params}} for c in CS}
    out = {"iba_ridge.G04": iba}
    out |= {f"iba_{k.replace('_', '.')}": {**iba, **v} for k, v in fam.items()}
    for r, t in recipes.items():
        raw = {"transforms.default": t, "iba.representation": "raw"}
        out[f"linear_ridge.{r}"] = raw
        out |= {f"linear_{k.replace('_', '.')}.{r}": {**raw, **v} for k, v in fam.items()}
        out[f"lasso.{r}"] = {"transforms.default": t, "iba.representation": "lasso"}
        for p in TREES:
            tag = f"nl{p['num_leaves']}_lr{p['learning_rate']}_n{p['n_estimators']}.{r}"
            out[f"lightgbm.{tag}"] = {**raw, "estimator.name": "lightgbm", "estimator.params": p}
            if objective:
                q = {**p, "objective": objective}
                out[f"lightgbm_{objective}.{tag}"] = {**raw, "estimator.name": "lightgbm", "estimator.params": q}
    return out


def engines(subset: str) -> dict:
    return {
        "id": f"engines_{subset.lower()}",
        "data": {"source": "cmapss", "params": {"subset": subset, "horizon": HORIZON}},
        "task": {"kind": "regression"},
        # sensors are noisy from flight to flight, so a mean over the last 24 flights is offered to every model
        "transforms": {"candidates": [["raw"], ["raw", "rolling_mean"], ["raw", "rolling_mean", "rolling_std"]]},
    }


def write(path: Path, spec: dict) -> None:
    class Plain(yaml.SafeDumper):
        def ignore_aliases(self, data):
            return True

    path.write_text(yaml.dump(spec, Dumper=Plain, sort_keys=False, width=120))
    print(path)


def specs() -> None:
    recipes = {
        "raw": ["raw"],
        "mean": ["raw", "rolling_mean"],
        "mean_std": ["raw", "rolling_mean", "rolling_std"],
    }
    question = (
        "E41, development: flights left until failure (at most 125) of NASA's simulated jet engines, FD001 training "
        "engines only, whole engines per fold. Does a time-to-event model on top of the IBA statements beat ridge?"
    )
    spec = {
        "name": "E41_engines",
        "stage": "development",
        "question": question,
        "base": {"evaluation": {"extra_metrics": ["concordance"]}},
        "datasets": [engines("FD001")],
        "variants": variants("cox", {"horizon": HORIZON}, recipes, IBA),
        "reference": "iba_ridge.G04",
    }
    write(SPEC, spec)
    recipes = {"raw": ["raw"], "raw_diff": ["raw", "diff"], "raw_diff_z": ["raw", "diff", "zscore"]}
    bikes = {
        "name": "E42_bikes",
        "stage": "development",
        "question": "E42, exploratory (E37 has already scored this hold-out): bikes rented in Seoul per hour, "
        "development folds only. Does a count model on top of the IBA statements beat ridge?",
        "base": {"evaluation": {"extra_metrics": ["poisson_deviance"]}},
        "datasets": [
            {
                "id": "seoul_bikes",
                "data": {"source": "expansion", "params": {"dataset": "seoul_bike_sharing_demand"}},
                "task": {"kind": "regression"},
            }
        ],
        "variants": variants("poisson", {}, recipes, {**IBA, **AUTO_GROUPS}, "poisson"),
        "reference": "iba_ridge.G04",
    }
    write(BIKES, bikes)


def choose(root: str) -> None:
    """The lowest development RMSE within each model; the test spec holds only these."""
    if TEST.exists():
        raise SystemExit(f"{TEST} exists: the settings are frozen")
    spec = load_spec(SPEC)
    df = summarise(spec, root)
    missing = set(spec["variants"]) - set(df["variant"])
    if missing:
        raise SystemExit(f"{len(missing)} development studies missing, e.g. {sorted(missing)[:3]}")
    df["model"] = df["variant"].str.split(".").str[0]
    best = df.sort_values(["value", "literals", "variant"]).groupby("model").head(1).set_index("model")
    OUT.mkdir(parents=True, exist_ok=True)
    chosen = {m: {"variant": r.variant, "rmse_development": r.value} for m, r in best.iterrows()}
    (OUT / "chosen_settings.json").write_text(json.dumps(chosen, indent=1))
    question = (
        "E41, test: the settings chosen on FD001's training engines, scored once on NASA's official test engines "
        "(last recorded flight of each). FD003, a second kind of fault, is refitted with the same settings."
    )
    test = {
        **{k: v for k, v in spec.items() if not k.startswith("_")},
        "name": "E41_engines_test",
        "stage": "confirmation",
        "question": question,
        "datasets": [engines("FD001"), engines("FD003")],
        "variants": {m: spec["variants"][c["variant"]] for m, c in chosen.items()},
        "reference": "iba_cox",
    }
    write(TEST, test)
    print(best[["variant", "value"]].to_string())


def gaps(df: pd.DataFrame, reference: str = "iba_cox", n_boot: int = 10000, seed: int = 0) -> pd.DataFrame:
    """RMSE per model and its difference from ``reference`` with a 95 % interval, resampling engines within a set."""
    loss = {(r.dataset, r.variant): pd.read_parquet(r["_loss"]).set_index("row")["loss"] for _, r in df.iterrows()}
    sets = sorted(df["dataset"].unique())
    rng = np.random.default_rng(seed)
    draws = {d: rng.integers(0, n, (n_boot, n)) for d in sets if (n := len(loss[d, reference]))}
    rows = []
    for scope in [*[[d] for d in sets], sets]:
        for v in sorted(df["variant"].unique()):
            a, b = [loss[d, v] for d in scope], [loss[d, reference].loc[loss[d, v].index] for d in scope]

            def rmse(parts, scope=scope):
                s = sum(p.to_numpy()[draws[d]].sum(1) for d, p in zip(scope, parts))
                return np.sqrt(s / sum(map(len, parts)))

            diff = rmse(a) - rmse(b)
            va, vb = (float(np.sqrt(pd.concat(x).mean())) for x in (a, b))
            lo, hi = np.quantile(diff, [0.025, 0.975])
            rows.append(
                {
                    "engines": " + ".join(scope),
                    "model": v,
                    "n": sum(map(len, a)),
                    "rmse": va,
                    "minus_reference": va - vb,
                    "low": lo,
                    "high": hi,
                }
            )
    return pd.DataFrame(rows)


def report(root: str) -> None:
    df = summarise(load_spec(TEST), root)
    if df.empty:
        raise SystemExit("no test results yet")
    out = gaps(df)
    out = out.merge(
        df.rename(columns={"dataset": "engines", "variant": "model"})[
            ["engines", "model", "m_concordance", "literals"]
        ],
        how="left",
    )
    OUT.mkdir(parents=True, exist_ok=True)
    out.to_csv(OUT / "test_scores.csv", index=False)
    print(out.round(3).to_string(index=False))


if __name__ == "__main__":
    step, root = (sys.argv[1:] + ["", "results"])[0], (sys.argv[2:] + ["results"])[0]
    if step == "specs":
        specs()
    elif step == "choose":
        choose(root)
    elif step == "report":
        report(root)
    else:
        raise SystemExit(__doc__)
