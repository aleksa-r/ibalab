"""Experiments: a YAML spec expands into studies (datasets x variants x seeds) that run in parallel,
resume after an interruption, and are summarised into a markdown report with paired tests.

    python -m ibalab.experiments run experiments/E1_init.yaml --jobs 4
    python -m ibalab.experiments report experiments/E1_init.yaml

Spec::

    name: E1_init
    question: Does starting the formula from correlations beat a random start?
    stage: development                 # or confirmation (frozen variants only)
    base: {iba: {search: none}}         # applied to every study
    datasets:
      - {id: occupancy, data: {source: occupancy}, task: {kind: binary}}
    variants:                           # dotted overrides on top of base + dataset
      correlation: {iba.init: correlation}
      random: {iba.init: random}
    seeds: {random: [0, 1, 2, 3, 4]}    # variants repeated with iba.seed = s
    # "{id}" in a string option is replaced by the dataset id, e.g. iba.llm_formula_file: priors/{id}_draw0.yaml
    reference: correlation              # paired comparisons are against this variant
    grid:                               # optional: every combination of named option bundles becomes a variant
      scaler: {rank: {iba.scaler: rank}, minmax: {iba.scaler: minmax}}
      lit: {L2: {iba.max_literals: 2}, sqrt: {iba.max_literals: sqrt}}
"""

from __future__ import annotations

import argparse
import copy
import json
import os
import sys
import time
import traceback
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import yaml

from .config import StudyConfig
from .evaluation import HIGHER_IS_BETTER, PRIMARY, block_bootstrap_ci, corrected_t, diebold_mariano


def _merge(a: dict, b: dict) -> dict:
    out = copy.deepcopy(a)
    for k, v in (b or {}).items():
        if isinstance(v, dict) and isinstance(out.get(k), dict):
            out[k] = _merge(out[k], v)
        else:
            out[k] = copy.deepcopy(v)
    return out


def _dotted(d: dict, overrides: dict) -> dict:
    out = copy.deepcopy(d)
    for key, value in (overrides or {}).items():
        if "." in key:
            section, option = key.split(".", 1)
            out.setdefault(section, {})[option] = value
        else:
            out[key] = _merge(out.get(key, {}), value) if isinstance(value, dict) else value
    return out


def _grid_variants(grid: dict) -> dict:
    """Cartesian product of named option bundles: ``{axis: {name: {dotted: value}}}`` -> variants named
    ``name1.name2...`` in axis order. An axis set to null by a dataset is left out."""
    import itertools

    # an axis or an option set to null (e.g. by one dataset) is left out
    axes = [(k, {n: o for n, o in v.items() if o is not None}) for k, v in grid.items() if v]
    axes = [(k, v) for k, v in axes if v]
    if not axes:
        return {}
    out = {}
    for combo in itertools.product(*[list(v.items()) for _, v in axes]):
        name = ".".join(n for n, _ in combo)
        ov: dict = {}
        for _, o in combo:
            ov.update(o or {})
        out[name] = ov
    return out


def expand(spec: dict) -> list[tuple[str, StudyConfig]]:
    """(study id, config) for every dataset x variant x seed in the spec."""
    out = []
    stage = spec.get("stage", "development")
    datasets = spec["datasets"]
    if isinstance(datasets, str):  # a named list in experiments/datasets.yaml, e.g. "standard"
        name, _, only = datasets.partition(":")
        catalogue = yaml.safe_load(Path(spec.get("_dir", "experiments"), "datasets.yaml").read_text())
        datasets = [d for d in catalogue[name] if not only or d["id"] in only.split(",")]
    for ds in datasets:
        ds = dict(ds)
        ds_id = ds.pop("id")
        grid = _merge(spec.get("grid", {}), ds.pop("grid", {}))
        variants = _merge(_grid_variants(grid), _merge(spec.get("variants", {}), ds.pop("variants", {})))
        for vname, ov in variants.items():
            if ov is None:  # a dataset can switch a variant off with `variant: null`
                continue
            for seed in spec.get("seeds", {}).get(vname, [None]):
                ov = {k: v.replace("{id}", ds_id) if isinstance(v, str) else v for k, v in ov.items()}
                d = _dotted(_merge(spec.get("base", {}), ds), ov)
                d.setdefault("evaluation", {})["stage"] = stage
                if seed is not None:
                    d.setdefault("iba", {})["seed"] = seed
                sid = f"{ds_id}/{vname}" + ("" if seed is None else f"_s{seed}")
                d["name"] = f"{spec['name']}/{sid}"
                out.append((sid, StudyConfig.from_dict(d)))
    return out


def load_spec(path: str | Path) -> dict:
    spec = yaml.safe_load(Path(path).read_text())
    spec["_dir"] = str(Path(path).parent)
    return spec


def results_dir(spec: dict, root: str | Path = "results") -> Path:
    return Path(root) / spec["name"] / spec.get("stage", "development")


def _run_one(sid: str, cfg_dict: dict, out: str) -> tuple[str, str, float]:
    from .pipeline import run_study

    cfg = StudyConfig.from_dict(cfg_dict)
    path = Path(out) / sid
    path.parent.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    try:
        res = run_study(cfg)
    except Exception:
        (path.parent / f"{path.name}.error.txt").write_text(traceback.format_exc())
        return sid, "error", time.time() - t0
    keep = (
        "formula",
        "formula_dict",
        "formula_per_class",
        "formula_per_label",
        "n_literals",
        "groups",
        "coefficients",
        "linear_model",
        "unweighted",
        "unused_weights",
        "search",
        "components",
        "explained",
        "selected",
        "n_features",
        "seconds",
        "split",
        "transforms",
        "temperature",
        "weights_per_label",
    )
    record = {
        "id": sid,
        "config": cfg.to_dict(),
        "fingerprint": cfg.fingerprint(),
        "metrics": res.metrics,
        "split_metrics": res.split_metrics,
        "seconds": res.seconds,
        "splits": [{k: v for k, v in r.info.items() if k in keep} for r in res.splits],
    }
    path.parent.joinpath(path.name + ".json").write_text(json.dumps(record, indent=1, default=_json_default))
    res.predictions[["row", "split", "loss"]].to_parquet(path.parent / (path.name + ".parquet"), index=False)
    return sid, "ok", time.time() - t0


def _json_default(o: Any):
    if isinstance(o, (np.integer,)):
        return int(o)
    if isinstance(o, (np.floating,)):
        return float(o)
    if isinstance(o, np.ndarray):
        return o.tolist()
    if isinstance(o, (set, frozenset)):
        return sorted(o)
    return str(o)


def run(
    spec_path: str | Path,
    jobs: int = 1,
    root: str | Path = "results",
    only: str | None = None,
    max_seconds: float | None = None,
    exclude: str | None = None,
) -> int:
    """Run the studies of a spec that are not done yet; returns how many are still to do.

    ``max_seconds`` stops starting new studies after that time (finished studies are kept), so a long
    experiment can be run in slices from an environment that limits the length of a command."""
    spec = load_spec(spec_path)
    out = results_dir(spec, root)
    todo = []
    for sid, cfg in expand(spec):
        if only and only not in sid:
            continue
        if exclude and any(x and x in sid for x in exclude.split(",")):
            continue
        done = out / f"{sid}.json"  # sid may contain dots (grid variants), so no with_suffix
        if done.exists() and json.loads(done.read_text()).get("fingerprint") == cfg.fingerprint():
            continue
        todo.append((sid, cfg.to_dict()))
    print(f"{spec['name']}: {len(todo)} studies to run -> {out}", flush=True)
    if not todo:
        return 0
    t0 = time.time()
    done = 0
    if jobs <= 1:  # one job runs in this process (no pool), so that debugging and tests see the same interpreter
        for sid, d in todo:
            if max_seconds is not None and time.time() - t0 > max_seconds:
                break
            sid, status, sec = _run_one(sid, d, str(out))
            done += 1
            print(
                f"[{done}/{len(todo)}] {status:5s} {sec:7.1f}s  {sid}   (elapsed {time.time() - t0:.0f}s)", flush=True
            )
        left = len(todo) - done
        if left:
            print(f"{spec['name']}: stopped after {max_seconds:.0f}s, {left} studies left", flush=True)
        return left
    with ProcessPoolExecutor(max_workers=jobs) as ex:
        queue = list(todo)
        running = {}
        while queue or running:
            late = max_seconds is not None and time.time() - t0 > max_seconds
            while queue and len(running) < jobs and not late:
                sid, d = queue.pop(0)
                running[ex.submit(_run_one, sid, d, str(out))] = sid
            if not running:
                break
            f = next(as_completed(running))
            running.pop(f)
            sid, status, sec = f.result()
            done += 1
            print(
                f"[{done}/{len(todo)}] {status:5s} {sec:7.1f}s  {sid}   (elapsed {time.time() - t0:.0f}s)", flush=True
            )
    left = len(todo) - done
    if left:
        print(f"{spec['name']}: stopped after {max_seconds:.0f}s, {left} studies left", flush=True)
    return left


# ----------------------------------------------------------------------------- report
def load_results(spec: dict, root: str | Path = "results") -> list[dict]:
    """The results of the studies the spec defines now. A file left from an earlier version of the spec (a study
    no longer in it, or one whose configuration changed and was not rerun) is skipped, with a warning, so a report
    never mixes old and new configurations."""
    out = results_dir(spec, root)
    want = {sid: cfg.fingerprint() for sid, cfg in expand(spec)}
    recs, stale, extra = [], [], []
    for p in sorted(out.rglob("*.json")):
        r = json.loads(p.read_text())
        if r.get("id") not in want:
            extra.append(r.get("id"))
            continue
        if r.get("fingerprint") != want[r["id"]]:
            stale.append(r["id"])
            continue
        r["_loss_path"] = str(p.parent / (p.name[: -len(".json")] + ".parquet"))
        recs.append(r)
    missing = len(want) - len(recs) - len(stale)
    if stale or missing or extra:
        print(
            f"{spec['name']}: {len(recs)} of {len(want)} studies reported; skipped {len(stale)} out of date "
            f"(e.g. {stale[:3]}) and {len(extra)} no longer in the spec; {missing} not run",
            file=sys.stderr,
        )
    return recs


def _variant(sid: str) -> tuple[str, str, str | None]:
    ds, v = sid.split("/", 1)
    if "_s" in v and v.rsplit("_s", 1)[1].isdigit():
        v, s = v.rsplit("_s", 1)
        return ds, v, s
    return ds, v, None


def summarise(spec: dict, root: str | Path = "results") -> pd.DataFrame:
    rows = []
    for r in load_results(spec, root):
        ds, v, s = _variant(r["id"])
        kind = r["config"]["task"]["kind"]
        m = r["metrics"]
        rows.append(
            {
                "dataset": ds,
                "variant": v,
                "seed": s,
                "task": kind,
                "primary": PRIMARY[kind],
                "value": m.get(PRIMARY[kind], np.nan),  # absent when a hold-out has no event (PR-AUC)
                "seconds": r["seconds"],
                "literals": np.mean([x.get("n_literals", np.nan) for x in r["splits"]]),
                **{f"m_{k}": val for k, val in m.items()},
                "_loss": r["_loss_path"],
                "_ts": r["config"]["data"]["source"],
                "_split_metrics": r["split_metrics"],
                "_splits": r["splits"],
            }
        )
    return pd.DataFrame(rows)


def paired(df: pd.DataFrame, reference: str, block: int = 24) -> pd.DataFrame:
    """Loss difference (variant - reference) per dataset, on the same test rows; seeds are averaged."""
    out = []
    for ds, g in df.groupby("dataset"):
        ref = g[g.variant == reference]
        if ref.empty or not all(Path(x).exists() for x in ref["_loss"]):
            continue  # the reference has no per-row losses here (a copied record): no paired tests
        lref = _mean_loss(ref)
        for v, gv in g.groupby("variant"):
            if v == reference or not all(Path(x).exists() for x in gv["_loss"]):
                continue  # no per-row losses kept for this result (e.g. a copied record): no paired test
            lv = _mean_loss(gv)
            j = lv.join(lref.rename(columns={"loss": "loss_ref"}), how="inner")
            d = (j["loss"] - j["loss_ref"]).to_numpy()
            lo, hi = block_bootstrap_ci(d, block)
            dm = diebold_mariano(d, block)
            prim = gv.iloc[0]["primary"]
            f_ref, f_v = _fold_metric(ref, prim), _fold_metric(gv, prim)
            same = f_v.index.equals(f_ref.index)
            ct = corrected_t((f_v - f_ref).to_numpy(), 1 / max(len(f_v), 2)) if same else {}
            out.append(
                {
                    "dataset": ds,
                    "variant": v,
                    "reference": reference,
                    "n": len(d),
                    "mean_loss_diff": float(d.mean()),
                    "rel_diff_%": 100 * float(d.mean() / j["loss_ref"].mean()),
                    "ci_low": lo,
                    "ci_high": hi,
                    "dm_p": dm["p_value"],
                    "fold_t_p": ct.get("p_value", np.nan),
                }
            )
    return pd.DataFrame(out)


def _fold_metric(g: pd.DataFrame, prim: str) -> pd.Series:
    """Primary metric per split, averaged over seeds."""
    rows = []
    for sm in g["_split_metrics"]:
        d = pd.DataFrame(sm).set_index("split")
        rows.append(d[prim] if prim in d else pd.Series(np.nan, index=d.index))
    return pd.concat(rows, axis=1).mean(axis=1)


def _mean_loss(g: pd.DataFrame) -> pd.DataFrame:
    parts = [pd.read_parquet(p)[["row", "loss"]] for p in g["_loss"]]
    return pd.concat(parts).groupby("row")[["loss"]].mean()


def _formula_section(df: pd.DataFrame, variants: list[str]) -> list[str]:
    """Formulas of the final split (first seed) for the listed variants, with linear coefficients."""
    out = []
    for v in variants:
        g = df[(df.variant == v) & (df.seed.isna() | (df.seed.astype(str) == "0"))]
        if g.empty or not any(sp and (sp[-1].get("formula") or sp[-1].get("formula_per_class")) for sp in g["_splits"]):
            continue
        out += [f"## Formulas of `{v}` (final split)", ""]
        for _, r in g.iterrows():
            if not r["_splits"]:  # a copied record keeps metrics only
                continue
            last = r["_splits"][-1]
            if last.get("formula"):
                coef = last.get("coefficients", {})
                out += [f"**{r.dataset}**", "", "| group | formula | coefficient |", "|---|---|---|"]
                for grp, f in last["formula"].items():
                    c = coef.get(grp)
                    out.append(f"| {grp} | {f} | {'' if c is None else f'{c:+.3f}'} |")
                out.append("")
            elif last.get("formula_per_class"):
                fpc = last["formula_per_class"]
                shown = list(fpc)[:4]
                out += [f"**{r.dataset}** (one formula per class; {len(shown)} of {len(fpc)} classes shown)", ""]
                for c in shown:
                    out.append(f"- *{c}*: " + " · ".join(f"{grp}: {f}" for grp, f in fpc[c].items()))
                out.append("")
    return out


def report(spec_path: str | Path, root: str | Path = "results", docs: str | Path = "docs/results") -> Path:
    spec = load_spec(spec_path)
    df = summarise(spec, root)
    if df.empty:
        raise SystemExit("no results yet")
    lines = [f"# {spec['name']} ({spec.get('stage', 'development')})", "", spec.get("question", "").strip(), ""]
    order = list(spec.get("variants", {}))
    for ds, g in df.groupby("dataset", sort=False):
        prim = g.iloc[0]["primary"]
        better = "higher" if prim in HIGHER_IS_BETTER else "lower"
        agg = g.groupby("variant").agg(
            value=("value", "mean"),
            sd=("value", "std"),
            seeds=("value", "size"),
            literals=("literals", "mean"),
            seconds=("seconds", "mean"),
        )
        agg = agg.reindex([v for v in order if v in agg.index] + [v for v in agg.index if v not in order])
        lines += [
            f"## {ds} — {g.iloc[0]['task']}, {prim} ({better} is better)",
            "",
            "| variant | " + prim + " | sd over seeds | seeds | literals | seconds |",
            "|---|---|---|---|---|---|",
        ]
        for v, r in agg.iterrows():
            sd = "" if pd.isna(r.sd) else f"{r.sd:.4f}"
            lit = "" if pd.isna(r.literals) else f"{r.literals:.1f}"
            lines.append(f"| {v} | {r.value:.4f} | {sd} | {int(r.seeds)} | {lit} | {r.seconds:.0f} |")
        lines.append("")
    ref = spec.get("reference")
    if ref:
        pt = paired(df, ref)
        if not pt.empty:
            lines += [
                f"## Paired comparison against `{ref}` (pointwise loss on identical test rows)",
                "",
                "Negative = the variant has lower loss than the reference. CI: moving-block bootstrap (95%). "
                "DM: Diebold-Mariano with HAC variance. Fold t: Nadeau-Bengio corrected t over splits.",
                "",
                "| dataset | variant | n | mean loss diff | rel. % | 95% CI | DM p | fold t p |",
                "|---|---|---|---|---|---|---|---|",
            ]
            for _, r in pt.iterrows():
                ft = "–" if pd.isna(r.fold_t_p) else f"{r.fold_t_p:.3f}"
                lines.append(
                    f"| {r.dataset} | {r.variant} | {r.n} | {r.mean_loss_diff:+.5f} | {r['rel_diff_%']:+.2f} | "
                    f"[{r.ci_low:+.5f}, {r.ci_high:+.5f}] | {r.dm_p:.3f} | {ft} |"
                )
            lines.append("")
    lines += _formula_section(df, spec.get("show_formulas", [ref] if ref else []))
    path = Path(docs) / f"{spec['name']}_{spec.get('stage', 'development')}.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines))
    df.drop(columns=[c for c in df.columns if c.startswith("_")]).to_csv(path.with_suffix(".csv"), index=False)
    print(path)
    return path


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(prog="python -m ibalab.experiments")
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    r.add_argument("spec", nargs="+")
    r.add_argument("--jobs", type=int, default=max(1, (os.cpu_count() or 2) - 0))
    r.add_argument("--root", default="results")
    r.add_argument("--only")
    r.add_argument("--exclude", help="comma-separated substrings of study ids to skip")
    r.add_argument("--max-seconds", type=float, help="stop starting new studies after this many seconds")
    p = sub.add_parser("report")
    p.add_argument("spec", nargs="+")
    p.add_argument("--root", default="results")
    p.add_argument("--docs", default="docs/results")
    a = ap.parse_args(argv)
    for s in a.spec:
        if a.cmd == "run":
            run(s, a.jobs, a.root, a.only, a.max_seconds, a.exclude)
        else:
            report(s, a.root, a.docs)


if __name__ == "__main__":
    main()
