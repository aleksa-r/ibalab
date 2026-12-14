"""E17: measure interpretability instead of claiming it.

For every confirmation task, the readable IBA set-up and the interpretable baselines are refitted on the
development splits (never the hold-out) and measured three ways:

* **size** — what a reader has to read: IBA = literals over all formulas (and the number of formulas the model on
  top weighs); lasso = selected inputs; tree = leaves; RuleFit = rules and linear terms with a non-zero weight
  (and their conditions); symbolic regression = nodes of the program. EBM is not refitted: it has one shape
  function per input plus its pairwise interactions (ten with the light settings).
* **stability** — whether the same explanation comes back: mean pairwise Jaccard similarity of the set of literals
  (IBA; "x about 82" counts as "x about ·", since the centre is re-estimated on each training part) or of the
  inputs the model uses (baselines), across the development splits; for search set-ups also across the three
  seeds on the same split.
* **faithfulness** — whether the explanation's ranking of terms matches what the model actually relies on: for
  models with a linear model on top (readable IBA, lasso), Spearman correlation between each term's weight
  (inputs are standardised, so |coefficient|, or its norm over classes) and the loss increase on the test rows
  when that term is replaced by its training mean; plus whether the top-weighted term is also the one whose
  removal hurts most.

    python scripts/interpretability.py run --max-seconds 150      # resumable; one file per task and model
    python scripts/interpretability.py report                     # docs/results/E17_interpretability.{md,csv}
"""

from __future__ import annotations

import argparse
import itertools
import json
import re
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

from ibalab.config import override
from ibalab.evaluation import pointwise_loss
from ibalab.experiments import expand, load_spec
from ibalab.pipeline import run_study

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results" / "E17_interpretability"
BASELINES = ["raw_lasso", "raw_tree", "raw_rulefit", "raw_symreg"]
BASELINES += [f"{b}_tuned" for b in BASELINES]  # settings tuned in development (E19), first nine tasks only
SOURCES = [  # spec, readable IBA variant(s), where the baselines live
    ("E12_confirmation", ["tuned_readable", "tuned_readable_s0", "tuned_readable_s1", "tuned_readable_s2"], None),
    ("E15_second_datasets_confirmation", ["recipe"], None),
    ("E18_multilabel_confirmation", ["recipe"], None),
    (
        "E11_stocknet_confirmation",
        ["both_prototypes_abc_s0", "both_prototypes_abc_s1", "both_prototypes_abc_s2"],
        "E11_stocknet_baselines_confirmation",
    ),
]
ABOUT = re.compile(r" about -?[0-9.e+-]+")


def items() -> list[tuple[str, str, object]]:
    """(task, model, config) for every measurement, development stage."""
    out = []
    for spec, readable, base_spec in SOURCES:
        studies = dict(expand(load_spec(ROOT / "experiments" / f"{spec}.yaml")))
        if base_spec:
            studies.update(expand(load_spec(ROOT / "experiments" / f"{base_spec}.yaml")))
        for sid, cfg in studies.items():
            task, variant = sid.split("/")
            if variant in readable or variant in BASELINES:
                model = (
                    "iba_readable" + (variant[-3:] if variant[-3:-1] == "_s" else "")
                    if variant in readable
                    else variant
                )
                out.append((task, model, override(cfg, **{"evaluation.stage": "development"})))
    return out


def literal_set(info: dict) -> set[str]:
    lits = set()
    for lab, fs in (info.get("formula_per_label") or {}).items():
        for g, f in fs.items():
            lits |= {f"{lab}|{g}|{ABOUT.sub(' about ·', x.strip())}" for x in f.split(" AND ") if x.strip()}
    if info.get("formula_per_class"):
        for c, fs in info["formula_per_class"].items():
            for g, f in fs.items():
                lits |= {f"{c}|{g}|{ABOUT.sub(' about ·', x.strip())}" for x in f.split(" AND ") if x.strip()}
    for g, f in (info.get("formula") or {}).items():
        lits |= {f"{g}|{ABOUT.sub(' about ·', x.strip())}" for x in f.split(" AND ") if x.strip()}
    return lits


def used_inputs(name: str, est, names: list[str]) -> tuple[set[str], dict]:
    m = est.model_
    name = name.removesuffix("_tuned")
    if name == "raw_lasso":
        return set(names), {"size": len(names)}
    if name == "raw_tree":
        feats = {names[i] for i in m.tree_.feature if i >= 0}
        return feats, {"size": int(m.get_n_leaves()), "depth": int(m.get_depth())}
    if name == "raw_rulefit":
        r = m._get_rules()
        r = r[r["coef"].abs() > 1e-12]
        feats = {names[int(i)] for rule in r["rule"] for i in re.findall(r"X(\d+)", rule)}
        conditions = int(sum(rule.count(" and ") + 1 for rule in r.loc[r["type"] == "rule", "rule"]))
        return feats, {"size": int(len(r)), "conditions": conditions}
    if name == "raw_symreg":
        prog = m._program
        feats = {names[int(i)] for i in re.findall(r"X(\d+)", str(prog))}
        return feats, {"size": int(prog.length_)}
    raise ValueError(name)


def faithfulness(task: str, split, est) -> dict:
    """Spearman(|weight|, loss increase when the term is set to its training mean) on the test rows."""
    from scipy.stats import spearmanr

    est_, Z = split.model
    if est_.name != "linear" or est_.constant_ or Z.shape[1] < 3:
        return {}
    coef = np.atleast_2d(est_._final().coef_)
    weight = np.linalg.norm(coef, axis=0)
    train, test = split.info["_train"], split.test
    classes = split.info.get("classes")
    base = float(np.mean(pointwise_loss(task, split.y, est_.predict(Z[test]), *([classes] if classes else []))))
    delta = []
    for j in range(Z.shape[1]):
        Zt = Z[test].copy()
        Zt[:, j] = Z[train, j].mean()
        loss = float(np.mean(pointwise_loss(task, split.y, est_.predict(Zt), *([classes] if classes else []))))
        delta.append(loss - base)
    delta = np.asarray(delta)
    rho = spearmanr(weight, delta).correlation if np.std(delta) > 0 and np.std(weight) > 0 else np.nan
    return {"faithfulness": float(rho), "top1_agrees": bool(np.argmax(weight) == np.argmax(delta))}


def measure(task: str, model: str, cfg) -> dict:
    t0 = time.time()
    res = run_study(cfg)
    splits = []
    for s in res.splits:
        # multilabel: one binary model per label; sizes add up, input sets are kept per label
        if "_per_label" in s.info:
            parts = [(f"label{j}", p) for j, p in enumerate(s.info["_per_label"])]
        else:
            parts = [(None, s)]
        rec = {"split": s.info["split"], "terms": 0, "items": [], "size": 0}
        faiths = []
        if all(p.model[0].constant_ for _, p in parts):
            continue  # a training part without a single event (SMD): nothing was fitted, nothing to measure
        for lab, p in parts:
            est, Z = p.model
            if est.constant_:
                continue
            rec["terms"] += int(Z.shape[1])
            if model.startswith("iba"):
                lits = literal_set(p.info)
                rec["items"] += sorted(f"{lab}|{x}" if lab else x for x in lits)
                rec["size"] += len(lits)
            else:
                feats, extra = used_inputs(model, est, p.info.get("_input_names", []))
                rec["items"] += sorted(f"{lab}|{x}" if lab else x for x in feats)
                rec["size"] += extra.pop("size")
                for k, v in extra.items():
                    rec[k] = rec.get(k, 0) + v
            faiths.append(faithfulness(cfg.task.kind if lab is None else "binary", p, est))
        faiths = [f for f in faiths if f]
        if faiths:
            rec["faithfulness"] = float(np.nanmean([f["faithfulness"] for f in faiths]))
            rec["top1_agrees"] = float(np.mean([f["top1_agrees"] for f in faiths]))
        splits.append(rec)
    return {
        "task": task,
        "model": model,
        "fingerprint": cfg.fingerprint(),
        "primary": res.primary,
        "seconds": round(time.time() - t0, 1),
        "splits": splits,
    }


def as_confirmed(df: pd.DataFrame) -> pd.DataFrame:
    """One row per task and model as confirmed: a tuned comparison model (``raw_x_tuned``) replaces ``raw_x``."""
    tuned = df[df.model.str.endswith("_tuned")]
    has = set(zip(tuned.task, tuned.model.str.removesuffix("_tuned")))
    keep = df[[(t, m) not in has for t, m in zip(df.task, df.model)]].copy()
    keep["model"] = keep.model.str.removesuffix("_tuned")
    return keep


def inputs_of(items: list[str], model: str) -> set[str]:
    """The inputs an explanation uses: for IBA the variables behind its literals, wherever they appear."""
    if not model.startswith("iba"):
        return set(items)
    out = set()
    for it in items:
        parts = it.split("|")
        lab = parts[0] + "|" if parts[0].startswith("label") else ""  # multilabel: per label, like the baselines
        out.add(lab + parts[-1].split(" ")[0])
    return out


def jaccard(a: set, b: set) -> float:
    return len(a & b) / len(a | b) if a | b else 1.0


def run(args) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    todo = [(t, m, c) for t, m, c in items() if not _current(OUT / f"{t}__{m}.json", c.fingerprint())]
    if args.only:
        todo = [x for x in todo if args.only in f"{x[0]}/{x[1]}"]
    if args.exclude:
        todo = [x for x in todo if not any(e in f"{x[0]}/{x[1]}" for e in args.exclude.split(","))]
    print(f"E17: {len(todo)} measurements to run", flush=True)
    t0 = time.time()
    for k, (task, model, cfg) in enumerate(todo):
        if args.max_seconds and time.time() - t0 > args.max_seconds:
            print(f"stopped after {time.time() - t0:.0f}s, {len(todo) - k} left", flush=True)
            break
        try:
            rec = measure(task, model, cfg)
            (OUT / f"{task}__{model}.json").write_text(json.dumps(rec))
            print(f"[{k + 1}/{len(todo)}] ok {rec['seconds']:7.1f}s {task}/{model}", flush=True)
        except Exception as e:  # noqa: BLE001 - one failed measurement must not stop the rest
            print(f"[{k + 1}/{len(todo)}] error {task}/{model}: {e!r}", flush=True)


def _current(path: Path, fingerprint: str) -> bool:
    """A measurement counts only if it was made with the configuration the specs define now."""
    return path.exists() and json.loads(path.read_text()).get("fingerprint") == fingerprint


def report(_args) -> None:
    rows = []
    want = {(t, m): c.fingerprint() for t, m, c in items()}
    recs = [json.loads(p.read_text()) for p in sorted(OUT.glob("*.json"))]
    old = [f"{r['task']}/{r['model']}" for r in recs if want.get((r["task"], r["model"])) != r.get("fingerprint")]
    if old:
        print(f"skipped {len(old)} measurements of configurations no longer in the specs: {old}", file=sys.stderr)
    recs = [r for r in recs if want.get((r["task"], r["model"])) == r.get("fingerprint")]
    by_task = {}
    for r in recs:
        by_task.setdefault(r["task"], {})[r["model"]] = r
    for task, models in by_task.items():
        seeds = [m for m in models if m.startswith("iba_readable_s")]
        for model, r in models.items():
            if model in seeds[1:]:
                continue
            sp = r["splits"]
            sets = [set(s["items"]) for s in sp]
            row = {
                "task": task,
                "model": "iba_readable" if model.startswith("iba") else model,
                "fingerprint": r["fingerprint"],
                "size": np.mean([s["size"] for s in sp]),
                "terms": np.mean([s["terms"] for s in sp]),
                "stability_splits": np.mean([jaccard(a, b) for a, b in itertools.combinations(sets, 2)])
                if len(sets) > 1
                else np.nan,
                "stability_inputs": np.mean(
                    [
                        jaccard(inputs_of(sorted(a), model), inputs_of(sorted(b), model))
                        for a, b in itertools.combinations(sets, 2)
                    ]
                )
                if len(sets) > 1
                else np.nan,
                "faithfulness": np.nanmean([s.get("faithfulness", np.nan) for s in sp])
                if any("faithfulness" in s for s in sp)
                else np.nan,
                "top1_agrees": np.mean([s["top1_agrees"] for s in sp if "top1_agrees" in s])
                if any("top1_agrees" in s for s in sp)
                else np.nan,
                "conditions": np.mean([s["conditions"] for s in sp]) if "conditions" in sp[0] else np.nan,
            }
            if model in seeds[:1] and len(seeds) > 1:  # same split, different seeds
                per = [[set(s["items"]) for s in models[m]["splits"]] for m in seeds]
                row["stability_seeds"] = np.mean(
                    [jaccard(a[i], b[i]) for a, b in itertools.combinations(per, 2) for i in range(len(a))]
                )
            rows.append(row)
    df = pd.DataFrame(rows)
    for extra in _args.extra_csv or []:  # rows measured on another machine (same script, its `report` csv)
        ex = pd.read_csv(extra)
        seed0 = {(t, m): f for (t, m), f in want.items()}
        for (t, m), f in want.items():  # the readable row of a search set-up is measured as its seed 0
            if m.startswith("iba_readable_s0"):
                seed0[(t, "iba_readable")] = f
        ok = [seed0.get((t, m)) == f for t, m, f in zip(ex.task, ex.model, ex.get("fingerprint", [None] * len(ex)))]
        if not all(ok):
            n_old = len(ok) - sum(ok)
            print(f"{extra}: skipped {n_old} rows of configurations no longer in the specs", file=sys.stderr)
        df = pd.concat([df, ex[ok]], ignore_index=True).drop_duplicates(["task", "model"], keep="first")
    out = Path(_args.out) if _args.out else ROOT / "docs" / "results" / "E17_interpretability"
    names = {
        "iba_readable": "IBA readable",
        "raw_lasso": "lasso",
        "raw_tree": "decision tree",
        "raw_rulefit": "RuleFit",
        "raw_symreg": "symbolic regression",
    }
    unit = {
        "iba_readable": "literals",
        "raw_lasso": "inputs",
        "raw_tree": "leaves",
        "raw_rulefit": "terms",
        "raw_symreg": "nodes",
    }
    names.update({f"{k}_tuned": f"{v}, tuned" for k, v in names.items() if k != "iba_readable"})
    unit.update({f"{k}_tuned": v for k, v in unit.items() if k != "iba_readable"})
    out_csv = df.copy()
    out_csv.to_csv(out.with_suffix(".csv"), index=False)
    df = as_confirmed(df)
    med = df.groupby("model").agg(
        tasks=("task", "nunique"),
        size=("size", "median"),
        stability=("stability_splits", "median"),
        stab_in=("stability_inputs", "median"),
        faith=("faithfulness", "median"),
        top1=("top1_agrees", "mean"),
    )
    lines = [
        "# E17 interpretability, measured",
        "",
        "Measured on the development splits only; the hold-out is not touched. Medians over tasks. "
        "Method: `scripts/interpretability.py`. Each comparison model is measured with the settings it was "
        "confirmed with: tuned in development (E19) on the first nine tasks, standard settings elsewhere (lasso "
        "penalty 0.05, tree depth 4, RuleFit 30 rules, gplearn parsimony 0.001). The csv also has the standard "
        "settings on the first nine tasks.",
        "",
        "- **Size**: what a reader has to read (IBA: literals over all formulas, all classes or labels).",
        "- **Stability, explanation**: mean pairwise Jaccard similarity, across the development splits, of the "
        'explanation itself: IBA\'s literals (group, variable, direction; "x about v" without its centre); for '
        "the baselines the inputs they use, which is all their explanation names.",
        "- **Stability, inputs**: the same on the inputs used, for every model (IBA: the variables behind its "
        "literals). This is the like-for-like comparison.",
        "- **Faithfulness**: Spearman correlation between a term's weight and the loss increase on the test rows "
        "when that term is replaced by its training mean; models with a linear model on top only.",
        "",
        "| model | tasks | median size | stability, explanation | stability, inputs | faithfulness | top term agrees |",
        "|---|---|---|---|---|---|---|",
    ]
    for m in ["iba_readable", "raw_lasso", "raw_tree", "raw_rulefit", "raw_symreg"]:
        if m not in med.index:
            continue
        r = med.loc[m]
        f = "" if np.isnan(r.faith) else f"{r.faith:.2f}"
        t1 = "" if np.isnan(r.top1) else f"{100 * r.top1:.0f}% of splits"
        lines.append(
            f"| {names[m]} | {int(r.tasks)} | {r['size']:.0f} {unit[m]} | {r.stability:.2f} | {r.stab_in:.2f} | "
            f"{f} | {t1} |"
        )
    iba = df[df.model == "iba_readable"]
    if "stability_seeds" in iba and iba["stability_seeds"].notna().any():
        lines += [
            "",
            f"Across the three search seeds on the same split, readable IBA's literals overlap with a median "
            f"Jaccard of {iba['stability_seeds'].median():.2f} "
            f"({int(iba['stability_seeds'].notna().sum())} tasks with search).",
        ]
    lines += [
        "",
        "## Per task",
        "",
        "| task | model | size | inputs on top (IBA: formulas) | stability, explanation | stability, inputs "
        "| stability across seeds | faithfulness |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for _, r in out_csv.sort_values(["task", "model"]).iterrows():
        ss = "" if np.isnan(r.get("stability_seeds", np.nan)) else f"{r['stability_seeds']:.2f}"
        ff = "" if np.isnan(r["faithfulness"]) else f"{r['faithfulness']:.2f}"
        lines.append(
            f"| {r.task} | {names[r.model]} | {r['size']:.1f} {unit[r.model]} | {r.terms:.1f} | "
            f"{r.stability_splits:.2f} | {r.stability_inputs:.2f} | {ss} | {ff} |"
        )
    lines += [
        "",
        "EBM (not refitted): one shape function per input plus ten pairwise interactions with the light "
        "settings; it uses every input on every split, so its input set is trivially stable, but each shape "
        "function is a curve to read rather than a statement.",
    ]
    out.with_suffix(".md").write_text("\n".join(lines) + "\n")
    print(out.with_suffix(".md"))


def main(argv=None) -> None:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    r.add_argument("--max-seconds", type=float, default=0)
    r.add_argument("--only", default="")
    r.add_argument("--exclude", default="")
    rp = sub.add_parser("report")
    rp.add_argument("--extra-csv", nargs="*", default=[])
    rp.add_argument("--out", default="")
    a = ap.parse_args(argv)
    {"run": run, "report": report}[a.cmd](a)


if __name__ == "__main__":
    main(sys.argv[1:])
