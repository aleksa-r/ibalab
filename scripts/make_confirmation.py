"""Write the round-2 confirmation spec (E12) from the stage-B results (E10, and E20 where it has run), chosen on
development splits only.

Per task: the best readable set-up and the best set-up overall from E10 and E20 (a search set-up is judged by its mean
over seeds and confirmed with the same three seeds), next to the default IBA model, the raw-variable benchmarks and
established interpretable models (lasso, Explainable Boosting Machine, a depth-4 decision tree, RuleFit, symbolic
regression; for multiclass tasks also a linear model on the same "about" inputs the formulas use, without formulas).
The comparison models also run with the settings tuned for them on the same development splits (E19), as
``raw_<model>_tuned``, so that tuned IBA is not set against untuned baselines. Where E23 (the model on top, with
the comparison models' grids) and E24 (bounded and calibrated log link) have run, the chosen set-ups take the setting
they chose in development: the same development-only rule, one stage later.

    python scripts/make_confirmation.py docs/results/E10_search_development.csv \
        docs/results/E20_search_space_development.csv
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

import pandas as pd
import yaml

from ibalab.experiments import expand, load_spec

ROOT = Path(__file__).resolve().parents[1]
HIGHER = {"pr_auc"}


def tuned_baselines() -> dict[str, dict[str, dict]]:
    """task -> {raw_<model>_tuned: overrides} from the best E19 development result per task and model."""
    csv = ROOT / "docs" / "results" / "E19_baseline_tuning_development.csv"
    if not csv.exists():
        return {}
    spec = yaml.safe_load((ROOT / "experiments" / "E19_baseline_tuning.yaml").read_text())
    res = pd.read_csv(csv)
    res["model"] = res["variant"].str.split(".").str[0]
    out: dict[str, dict[str, dict]] = {}
    for ds in spec["datasets"]:
        g = res[res.dataset == ds["id"]]
        if g.empty:
            continue
        hi = g["primary"].iloc[0] in HIGHER
        for model, gm in g.groupby("model"):
            grid = [v for v in ds["variants"] if v.split(".")[0] == model]
            if gm["value"].notna().sum() < len(grid):  # pick only from a finished grid
                print(f"warning: E19 {ds['id']}/{model}: {len(gm)} of {len(grid)} done; not added", file=sys.stderr)
                continue
            best = gm.sort_values("value", ascending=not hi)["variant"].iloc[0]
            out.setdefault(ds["id"], {})[f"raw_{model}_tuned"] = ds["variants"][best]
    return out


RETUNE_KEYS = ("estimator.params", "estimator.calibration", "iba.link_floor")


def retuned() -> dict[tuple[str, str], dict[str, dict]]:
    """(task, family) -> {seed suffix: overrides} chosen in E24 (link and calibration, which also crosses C) or else
    E23 (the model on top), on development splits; the family is 'readable' or 'overall' (an 'overall' set-up equal
    to the readable one was tuned as 'readable'). Settings that win nothing over the one used so far are left out."""
    sys.path.insert(0, str(ROOT / "scripts"))
    from make_extensions import _best, _dev, _seeded

    out: dict[tuple[str, str], dict[str, dict]] = {}
    for name in ("E23_estimator_tuning", "E24_link_calibration"):  # E24 last: it overrides E23 where both ran
        if not (ROOT / "docs" / "results" / f"{name}_development.csv").exists():
            continue
        spec = yaml.safe_load((ROOT / "experiments" / f"{name}.yaml").read_text())
        dev = _dev(name)
        for ds in spec["datasets"]:
            for fam, g in dev[dev.dataset == ds["id"]].groupby("family"):
                pick = _best(g)
                if pick in ("default", "f6.raw.C1"):
                    out.pop((ds["id"], fam), None)
                    continue
                chosen = {}
                defaults = {"iba.link_floor": 1e-6, "estimator.calibration": "none"}
                for v, ov in ds["variants"].items():
                    f, sfx = _seeded(v)
                    if f == f"{fam}.{pick}":
                        chosen[sfx] = {k: x for k, x in ov.items() if defaults.get(k, object()) != x}
                out[(ds["id"], fam)] = chosen
    return out


def _machinery(family: str) -> int:
    """How much a set-up adds to the plain formulas: none < "about" attributes or automatic transformations < one
    search < both < two statements per group."""
    rank = {"none": 0, "autotf": 1, "about": 1, "about_log": 1, "abc": 2, "pso": 2, "de": 2, "llm_abc": 2}
    rank.update({"autotf_abc": 3, "abc_wide": 5, "pso_wide": 5, "de_wide": 5})
    return rank.get(family.split("_", 1)[1], 4)


def main(csv: str, csv20: str | None = None) -> None:
    e10 = yaml.safe_load((ROOT / "experiments" / "E10_search.yaml").read_text())
    tuned = tuned_baselines()
    second = retuned()
    res = pd.read_csv(csv).assign(stage=0)
    e20 = {}
    if csv20 and Path(csv20).exists():  # the wider search space (E20) joins the candidates, E10 first in a tie
        spec20 = yaml.safe_load((ROOT / "experiments" / "E20_search_space.yaml").read_text())
        e20 = {d["id"]: d["variants"] for d in spec20["datasets"]}
        res20 = pd.read_csv(csv20).assign(stage=1)
        # an E10 family whose runs E20 repeats with more seeds (same configurations) is judged on all of E20's seeds
        prints = {}
        for name in ("E10_search", "E20_search_space"):
            for sid, c in expand(load_spec(ROOT / "experiments" / f"{name}.yaml")):
                task, var = sid.split("/")
                prints.setdefault((name, task, re.sub(r"_s\d+$", "", var)), set()).add(c.fingerprint())
        dup = {
            (t, f)
            for (n, t, f), fp in prints.items()
            if n == "E10_search"
            and any(n2 == "E20_search_space" and t2 == t and fp <= fp2 for (n2, t2, _), fp2 in prints.items())
        }
        res = res[[(d, v) not in dup for d, v in zip(res.dataset, res.variant)]]
        res = pd.concat([res, res20], ignore_index=True)
    res["family"] = res["variant"]  # the report already splits a trailing _s<seed> into the seed column
    datasets, chosen = [], {}
    current = yaml.safe_load((ROOT / "experiments" / "E12_confirmation.yaml").read_text())
    for ds in e10["datasets"]:
        g = res[res.dataset == ds["id"]]
        if g.empty:  # stage B not finished for this task: keep its current entry, and say so
            print(f"warning: no E10 results for {ds['id']}; its E12 entry is left as it is", file=sys.stderr)
            datasets.append(next(d for d in current["datasets"] if d["id"] == ds["id"]))
            chosen[ds["id"]] = current["chosen_in_development"][ds["id"]]
            continue
        hi = g["primary"].iloc[0] in HIGHER
        fam = g.groupby("family")["value"].mean()
        stage = g.groupby("family")["stage"].min()
        if ds["id"] in e20:  # an E20 family counts only once all its seeds have finished
            done = g[g.stage == 1].groupby("family")["value"].count()
            want = pd.Series([re.sub(r"_s\d+$", "", v) for v in e20[ds["id"]]]).value_counts()
            fam = fam[[f for f in fam.index if stage[f] == 0 or done.get(f, 0) == want.get(f, 0)]]
        # ties (identical development values) go to the simpler set-up, then to E10 over E20, then to the one ranked
        # higher in stage A
        fam = fam.loc[
            sorted(fam.index, key=lambda f: ((-1 if hi else 1) * round(fam[f], 9), _machinery(f), stage[f], f))
        ]
        readable_fams = [f for f in fam.index if not f.startswith("best")]
        picks = {"tuned_readable": readable_fams[0], "tuned_overall": fam.index[0]}
        variants = {}
        retune_note = {}
        for label, family in picks.items():
            pool = ds["variants"] if stage[family] == 0 else e20[ds["id"]]
            members = sorted(v for v in pool if re.sub(r"_s\d+$", "", v) == family)
            ov = pool[members[0]]
            fam2 = (
                "readable"
                if label == "tuned_readable" or picks["tuned_overall"] == picks["tuned_readable"]
                else "overall"
            )
            extra = second.get((ds["id"], fam2), {})
            if ov.get("iba.search", "none") != "none":  # a search set-up is confirmed with three seeds
                for seed in (0, 1, 2):
                    sov = {**ov, "iba.seed": seed}
                    if f"_s{seed}" in extra:
                        sov = {**sov, **{k: v for k, v in extra[f"_s{seed}"].items() if k in RETUNE_KEYS}}
                    variants[f"{label}_s{seed}"] = sov
            else:
                variants[label] = {**ov, **{k: v for k, v in extra.get("", {}).items() if k in RETUNE_KEYS}}
            if extra:
                any_ov = next(iter(extra.values()))
                retune_note[label] = ", ".join(f"{k}={any_ov[k]}" for k in RETUNE_KEYS if k in any_ov)
        default_tf = {
            "ett_change": ["raw", "diff"],
            "ett_rise": ["raw", "diff"],
            "jena_change": ["raw", "diff"],
            "skab": ["raw", "rolling_std"],
        }.get(ds["id"], ["raw"])
        variants["default_iba"] = {"transforms.default": default_tf, "iba.search": "none"}
        variants["raw_linear"] = {"transforms.default": default_tf, "iba.representation": "raw"}
        variants["raw_lightgbm"] = {
            "transforms.default": default_tf,
            "iba.representation": "raw",
            "estimator.name": "lightgbm",
        }
        # established interpretable models on the same raw variables
        variants["raw_lasso"] = {"transforms.default": default_tf, "iba.representation": "lasso"}
        for est in ("ebm", "ebm_full", "tree") + (() if ds["task"]["kind"] == "multiclass" else ("rulefit", "symreg")):
            variants[f"raw_{est}"] = {
                "transforms.default": default_tf,
                "iba.representation": "raw",
                "estimator.name": est,
            }
        if ds["task"]["kind"] == "multiclass":  # control for the "about" predicates: same inputs, no formulas
            variants["raw_about_linear"] = {"transforms.default": default_tf, "iba.representation": "raw_about"}
        variants.update(tuned.get(ds["id"], {}))  # comparison models tuned in development (E19)
        entry = {k: v for k, v in ds.items() if k != "variants"}
        entry["variants"] = variants
        datasets.append(entry)
        chosen[ds["id"]] = {
            k: f"{v} ({fam[v]:.4f} in development{', E20' if stage[v] else ''})"
            + (f"; model on top / link: {retune_note[k]} (E23/E24)" if k in retune_note else "")
            for k, v in picks.items()
        }
    spec = {
        "name": "E12_confirmation",
        "stage": "confirmation",
        "question": "Round 2, stage C: the set-ups chosen in E9-E10 and E20 on development splits (with the model on "
        "top and the log link tuned in E23 and E24), run once on the hold-out next to the default IBA model, the "
        "raw-variable benchmarks and established interpretable models.",
        "chosen_in_development": chosen,
        "base": e10["base"],
        "datasets": datasets,
        "reference": "default_iba",
        "show_formulas": ["tuned_readable", "tuned_readable_s0"],
    }
    out = ROOT / "experiments" / "E12_confirmation.yaml"
    out.write_text(yaml.safe_dump(spec, sort_keys=False, width=120))
    print(out, sum(len(d["variants"]) for d in datasets), "studies")
    print(yaml.safe_dump(chosen, sort_keys=False))


if __name__ == "__main__":
    main(*sys.argv[1:3])
