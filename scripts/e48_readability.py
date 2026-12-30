"""E48: size, stability and faithfulness of the final recipe (recipe-v1) beside EBM, lasso and a tree.

Plan: docs/results/E48_PLAN.md. Every model has the setting E37 chose for the task and is refitted on the task's
development splits; the hold-outs are never scored. One file per task, model and split, so a run can be resumed.

    export IBALAB_EXPANSION=local/prepared OMP_NUM_THREADS=1
    python scripts/e48_readability.py run OUT_DIR --jobs 4 [--models iba,ebm] [--only TASK,TASK]
    python scripts/e48_readability.py check OUT_DIR E37_SELECTION_DIR     # refits against E37's stored scores
    python scripts/e48_readability.py report OUT_DIR                      # docs/results/E48/*.csv and the summary
"""

from __future__ import annotations

import argparse
import itertools
import json
import re
import time
import warnings
from concurrent.futures import ProcessPoolExecutor, as_completed
from dataclasses import replace
from pathlib import Path

import numpy as np
import pandas as pd

from ibalab.config import override
from ibalab.data.sources import load
from ibalab.estimators import Estimator
from ibalab.evaluation import metrics, multilabel_metrics, pointwise_loss
from ibalab.experiments import expand, load_spec
from ibalab.pipeline import (
    Prepared,
    _binary_labels,
    _impute,
    prepare,
    represent,
    resolve_groups,
    run_split,
    study_splits,
)

ROOT = Path(__file__).resolve().parents[1]
SPEC = ROOT / "experiments" / "E37_confirmation_holdout.yaml"
DOCS = ROOT / "docs" / "results" / "E48"
MODELS = ["iba", "ebm", "lasso", "tree"]
CUT_EBM = "cut"  # the follow-up: EBM cut to IBA's number of literals, asked for by name
IMAGES = {"ham10000", "pneumoniamnist"}  # nameless inputs, see the plan
PRIMARY = {"regression": "rmse", "anomaly": "pr_auc"}  # log loss otherwise
SHARE, MONOTONE_R2, N_COMMON, N_IMPORTANCE, N_FAITH = 0.90, 0.95, 1000, 5000, 5000
SEED = 712279371
CUT = re.compile(r" (about|above) -?[\d.]+(e[+-]?\d+)?$")


# ------------------------------------------------------------------------------------------- the fits
def studies(models=MODELS) -> dict[tuple[str, str], object]:
    """(task, model) -> configuration, with the setting E37 chose, on the development splits."""
    if CUT_EBM in models:
        rest = [m for m in models if m != CUT_EBM]
        ebm = {(t, CUT_EBM): cfg for (t, _), cfg in studies(["ebm"]).items()}
        return {**(studies(rest) if rest else {}), **ebm}
    spec = load_spec(SPEC)
    spec["datasets"] = [
        {**d, "variants": {v: c for v, c in d["variants"].items() if v.split(".")[0] in models}}
        for d in spec["datasets"]
        # without an EBM it is a development partner, kept there for the carry-over
        if d["id"] not in IMAGES and any(v.startswith("ebm") for v in d["variants"])
    ]
    out = {}
    for sid, cfg in expand(spec):
        task, variant = sid.split("/", 1)
        out[task, variant.split(".")[0]] = override(cfg, **{"evaluation.stage": "development"})
    return out


def plan_of(cfg):
    """The splits of a study and one (label, Prepared) per binary model: the same as ``pipeline.run_study``."""
    frame = load(cfg.data.source, **cfg.data.params)
    if cfg.task.kind != "multilabel":
        prep = prepare(cfg, frame)
        return study_splits(prep), [(None, prep)]
    labels = list(cfg.task.labels or frame.meta.get("labels"))
    cfgs = [override(cfg, **{"task.kind": "binary", "task.labels": None, "task.target": lab}) for lab in labels]
    b = prepare(cfgs[0], frame)
    Y = np.column_stack([frame.df[lab].to_numpy(float) for lab in labels])
    card = np.minimum(Y.sum(1), 4).astype(int).astype(str)
    strat = Prepared(cfgs[0], b.frame, "multiclass", card, b.X, b.origin, b.rows, None, b.purge)
    preps = [
        (lab, Prepared(c, b.frame, "binary", Y[:, j], b.X, b.origin, b.rows, None, b.purge))
        for j, (lab, c) in enumerate(zip(labels, cfgs))
    ]
    return study_splits(strat), preps


# ------------------------------------------------------------------------------------------- terms
def variable(prep: Prepared, name: str) -> str:
    """The input behind a literal or a design column; a categorical's levels are one input."""
    col = name if name in prep.origin else CUT.sub("", name)
    if col not in prep.origin:
        raise KeyError(f"no input behind {name!r}")
    base = prep.origin[col]
    return next((u for u, cols in prep.frame.units.items() if base in cols), base)


def iba_terms(prep: Prepared, info: dict) -> tuple[list[list[str]], list[str]]:
    """Per statement: the names of its literals; and every literal as text without the value it is cut at."""
    if "_solutions" in info:
        spaces = [(f"{c}|", info["_spaces"][c], sol) for c, sol in info["_solutions"].items()]
    else:
        spaces = [("", info["_space"], info["_solution"])]
    terms, texts = [], []
    for prefix, space, sol in spaces:
        for g, lits in enumerate(sol):
            if lits is None:
                continue
            named = [(space.names[space.members[g][j]], pos) for j, pos in sorted(lits)]
            terms.append([n for n, _ in named])
            for n, pos in named:
                short = CUT.sub(lambda m: f" {m.group(1)} ·", n)
                texts.append(f"{prefix}{space.groups[g]}|{short}|{pos}")
    return terms, texts


def _classes(C: np.ndarray, task: str) -> np.ndarray:
    """rows x terms x outputs; several classes are centred, since only their differences matter."""
    C = np.asarray(C, dtype=np.float64)
    C = C[:, :, None] if C.ndim == 2 else C
    return C - C.mean(axis=2, keepdims=True) if C.shape[2] > 1 else C


class Additive:
    """A fitted model as intercept + sum of terms: ``contributions(rows)``, what each term names, and ``predict``."""

    def __init__(self, prep, res, model: str, task: str):
        self.est, self.Z = res.model
        self.task, self.model = task, model
        info, m = res.info, self.est.model_
        names = info.get("_input_names", [])
        if model == "iba":
            self.parts, self.texts = iba_terms(prep, info)
        elif model == "lasso":
            self.parts = [[n] for n in names]
        else:
            self.parts = [[names[i] for i in t] for t in m.term_features_]
        self.inputs = [sorted({variable(prep, n) for n in p}) for p in self.parts]
        self.columns = [sorted(set(p)) for p in self.parts]

    def raw(self, rows) -> np.ndarray:
        Z, m = self.Z[rows], self.est.model_
        if self.model in ("iba", "lasso"):
            C = self.est.contributions(Z)
        else:
            C = m.eval_terms(Z)
        return _classes(C, self.task)

    def fit_centre(self, rows) -> np.ndarray:
        """Mean contribution of every term on training rows; returns the contributions there, centred."""
        C = self.raw(rows)
        self.centre = C.mean(axis=0)
        self.intercept = self._score(rows, C - self.centre)
        return C - self.centre

    def _score(self, rows, C) -> np.ndarray:
        """Intercept of the additive form, from the model's own predictions; fails when the form is not exact."""
        p = self.est.predict(self.Z[rows])
        if self.task == "regression":
            s = p[:, None]
        elif self.task == "multiclass":
            s = np.log(np.clip(p, 1e-300, None))
            s = s - s.mean(axis=1, keepdims=True)
        else:
            q = np.clip(np.asarray(p, float), 1e-300, 1 - 1e-16)
            s = (np.log(q) - np.log1p(-q))[:, None]
        d = s - C.sum(axis=1)
        inner = np.all(np.abs(s) < 25, axis=1)  # probabilities at 0 or 1 have lost their score
        d = d[inner] if inner.any() else d
        mid = np.median(d, axis=0)
        off = float(np.max(np.abs(d - mid)))
        if off > 1e-3 * (1.0 + float(np.abs(s).max())):
            raise ValueError(f"{self.model}: terms do not add up to the prediction (off by {off:.3g})")
        return mid

    def contributions(self, rows) -> np.ndarray:
        return self.raw(rows) - self.centre

    def prediction(self, score: np.ndarray) -> np.ndarray:
        if self.task == "regression":
            return score[:, 0]
        if self.task == "multiclass":
            e = np.exp(score - score.max(axis=1, keepdims=True))
            return e / e.sum(axis=1, keepdims=True)
        return 1.0 / (1.0 + np.exp(-np.clip(score[:, 0], -500, 500)))


def importance(C: np.ndarray) -> np.ndarray:
    return np.abs(C).mean(axis=0).sum(axis=1)


def strongest(imp: np.ndarray, share: float = SHARE) -> np.ndarray:
    """The fewest terms that together carry ``share`` of the importance, strongest first."""
    order = np.argsort(-imp, kind="stable")
    if imp.sum() <= 0:
        return order[:0]
    return order[: int(np.searchsorted(np.cumsum(imp[order]) / imp.sum(), share - 1e-12)) + 1]


def within_budget(imp: np.ndarray, parts: list[int], budget: int) -> list[int]:
    """Terms from the strongest down, each kept if it still fits in ``budget`` parts (at least the strongest)."""
    keep, used = [], 0
    for j in np.argsort(-imp, kind="stable"):
        if imp[j] > 0 and used + parts[j] <= budget:
            keep.append(int(j))
            used += parts[j]
    return keep or [int(np.argmax(imp))]


def per_input(C: np.ndarray, inputs: list[list[str]], names: list[str]) -> np.ndarray:
    """rows x inputs x outputs: a term's contribution shared equally among the inputs it names."""
    W = np.zeros((C.shape[1], len(names)))
    at = {n: i for i, n in enumerate(names)}
    for j, ins in enumerate(inputs):
        for n in ins:
            W[j, at[n]] = 1.0 / len(ins)
    return np.einsum("rto,ti->rio", C, W)


def tree_contributions(m, Z: np.ndarray, names: list[str], variables: list[str], clf: bool) -> np.ndarray:
    """Each step down the tree changes the prediction; the change belongs to the input the step asks about."""
    t = m.tree_
    value = t.value[:, 0, :]
    if clf:
        value = value / value.sum(axis=1, keepdims=True)
        value = value[:, 1:] if value.shape[1] == 2 else value
    path = m.decision_path(np.asarray(Z, dtype=np.float32)).tocsc()
    at = {n: i for i, n in enumerate(names)}
    A = np.zeros((len(Z), len(names), value.shape[1]))
    for node in range(t.node_count):
        for child in (t.children_left[node], t.children_right[node]):
            if child >= 0:
                rows = path.indices[path.indptr[child] : path.indptr[child + 1]]
                A[rows, at[variables[t.feature[node]]]] += value[child] - value[node]
    return A


def monotone_share(C: np.ndarray, imp_out: np.ndarray, model: Additive, rows) -> float:
    """Share of EBM's importance in one-input curves that a rising or falling curve reproduces (R2 >= 0.95)."""
    from sklearn.isotonic import IsotonicRegression

    good = 0.0
    for j, t in enumerate(model.est.model_.term_features_):
        if len(t) > 1:
            continue
        x = model.Z[rows, t[0]]
        for o in range(C.shape[2]):
            f = C[:, j, o]
            var = float(np.sum((f - f.mean()) ** 2))
            if var <= 0:
                continue
            fits = [IsotonicRegression(increasing=up).fit_transform(x, f) for up in (True, False)]
            best = min(float(np.sum((f - g) ** 2)) for g in fits)
            if 1 - best / var >= MONOTONE_R2:
                good += imp_out[j, o]
    return good / float(imp_out.sum()) if imp_out.sum() > 0 else np.nan


def faithfulness(model: Additive, imp: np.ndarray, res, classes) -> dict:
    """Spearman(importance, rise of the test loss when a term is set to its training mean); also with |weight|."""
    from scipy.stats import spearmanr

    if len(imp) < 3:
        return {}
    rng = np.random.default_rng(SEED)
    pick = np.arange(len(res.test))
    pick = pick if len(pick) <= N_FAITH else np.sort(rng.choice(pick, N_FAITH, replace=False))
    C, y = model.contributions(res.test[pick]), res.y[pick]
    score = model.intercept + C.sum(axis=1)
    kw = [classes] if classes else []

    def loss(s):
        return float(np.mean(pointwise_loss(model.task, y, model.prediction(s), *kw)))

    base = loss(score)
    rise = np.array([loss(score - C[:, j]) - base for j in range(C.shape[1])])

    def rho(a):
        return float(spearmanr(a, rise).correlation) if np.std(a) > 0 and np.std(rise) > 0 else np.nan

    out = {"faithfulness": rho(imp), "top_agrees": bool(np.argmax(imp) == np.argmax(rise))}
    if model.model in ("iba", "lasso"):  # E17's version
        out["faithfulness_weight"] = rho(np.linalg.norm(np.atleast_2d(model.est._final().coef_), axis=0))
    return out


# ------------------------------------------------------------------------------------------- one split
def measure(task: str, model: str, cfg, split: int, out: Path) -> dict:
    t0 = time.time()
    warnings.filterwarnings("ignore", message="For multiclass we cannot currently visualize pairs")
    plan, preps = plan_of(cfg)
    name, train, test = plan[split]
    dev = np.unique(np.concatenate([np.concatenate([tr, te]) for _, tr, te in plan]))
    rng = np.random.default_rng(SEED)
    common = np.sort(rng.choice(dev, min(N_COMMON, len(dev)), replace=False))
    imp_rows = train if len(train) <= N_IMPORTANCE else np.sort(rng.choice(train, N_IMPORTANCE, replace=False))
    X_full = _impute(preps[0][1].X, train)
    budgets = json.loads((out / f"{task}__iba__{split}.json").read_text())["parts"] if model in ("ebm", CUT_EBM) else {}
    if model == CUT_EBM:
        stored = json.loads((out / f"{task}__ebm__{split}.json").read_text())["labels"]
        full = {r["label"] or "all": r for r in stored}
        before = np.load(out / f"{task}__ebm__{split}.npz")
    recs, arrays = [], {}
    for lab, prep in preps:
        kind = "binary" if lab else cfg.task.kind
        fit_task = kind if kind in ("regression", "multiclass") else "binary"
        key = lab or "all"
        if model == CUT_EBM:
            prep = cut_prep(prep, train, X_full, fit_task, full[key], budgets[key]) if key in budgets else prep
        res = run_split(prep, train, test, X_full)
        arrays[f"{key}|y"], arrays[f"{key}|pred"] = res.y.astype(str) if kind == "multiclass" else res.y, res.pred
        if model == CUT_EBM:
            was = before[f"{key}|refit"] if f"{key}|refit" in before else before[f"{key}|pred"]
            if not np.allclose(res.pred, was, rtol=1e-6, atol=1e-9):
                raise ValueError(f"not the cut EBM of the first run (off by {np.abs(res.pred - was).max():.3g})")
        classes = res.info["classes"]
        rec = {"label": lab, "classes": classes and [str(c) for c in classes]}
        recs.append(rec)
        est, Z = res.model
        if est.constant_:  # one class only in this training part, or no statement
            rec["constant"] = True
            continue
        if model == "tree":
            names = res.info["_input_names"]
            var = [variable(prep, n) for n in names]
            used = sorted({var[i] for i in est.model_.tree_.feature if i >= 0})
            A = tree_contributions(est.model_, Z[common], used, var, fit_task != "regression")
            whole = np.abs(tree_contributions(est.model_, Z[imp_rows], used, var, fit_task != "regression"))
            t = est.model_.tree_
            splits_ = int((t.feature >= 0).sum())
            strong = strongest(whole.mean(axis=0).sum(axis=1))
            rec |= {"terms": int(est.model_.get_n_leaves()), "parts": splits_, "inputs": used}
            rec |= {"inputs90": [used[i] for i in strong]}
        else:
            add = Additive(prep, res, model, fit_task)
            C = add.fit_centre(imp_rows)
            imp_out = np.abs(C).mean(axis=0)
            imp = imp_out.sum(axis=1)
            strong = strongest(imp)
            n_parts = [len(p) for p in add.parts]
            used = sorted({v for ins, i in zip(add.inputs, imp) for v in ins if i > 0})
            rec |= {
                "terms": len(add.parts),
                "parts": int(sum(n_parts)),
                "terms90": len(strong),
                "parts90": int(sum(n_parts[j] for j in strong)),
                "inputs": used,
                "inputs90": sorted({v for j in strong for v in add.inputs[j]}),
                "importance": imp.round(8).tolist(),
                "columns": add.columns,
                **faithfulness(add, imp, res, classes),
            }
            all_names = sorted({v for ins in add.inputs for v in ins})
            A = per_input(add.contributions(common), add.inputs, all_names)
            used = all_names
            if model == "iba":
                rec["literals"] = sorted(add.texts)
            if model == "ebm":
                rec["pair_share"] = float(imp[[len(p) > 1 for p in add.parts]].sum() / imp.sum())
                rec["monotone_share"] = monotone_share(C, imp_out, add, imp_rows)
                b = budgets.get(key)
                if b:
                    Ct = add.contributions(test)
                    for cut, keep in (
                        ("drop_parts", within_budget(imp, n_parts, b["parts"])),
                        ("drop_terms", within_budget(imp, [1] * len(imp), b["terms"])),
                    ):
                        arrays[f"{key}|{cut}"] = add.prediction(add.intercept + Ct[:, keep].sum(axis=1))
                    keep = within_budget(imp, n_parts, b["parts"])
                    rec |= {"cut_terms": len(keep), "cut_parts": int(sum(n_parts[j] for j in keep))}
                    arrays[f"{key}|refit"] = refit_ebm(est, Z, train, test, res, keep, fit_task, prep)
        arrays[f"{key}|A"] = A.astype(np.float32)
        rec["A_inputs"] = used
    rec = {
        "task": task,
        "model": model,
        "split": split,
        "kind": cfg.task.kind,
        "fingerprint": cfg.fingerprint(),
        "seconds": round(time.time() - t0, 1),
        "labels": recs,
    }
    if model == "iba":
        rec["parts"] = {
            r["label"] or "all": {"parts": r["parts"], "terms": r["terms"]} for r in recs if not r.get("constant")
        }
    np.savez_compressed(out / f"{task}__{model}__{split}.npz", **arrays)
    (out / f"{task}__{model}__{split}.json").write_text(json.dumps(rec))  # last: marks the unit as done
    return rec


def cut_params(params: dict, kept: list[tuple[int, ...]], n_inputs: int) -> dict:
    """EBM's settings with only the kept curves (one input) and heat maps (two)."""
    mains = {t[0] for t in kept if len(t) == 1}
    return {
        **params,
        "interactions": [t for t in kept if len(t) > 1],
        "exclude": [(i,) for i in range(n_inputs) if i not in mains],
    }


def cut_prep(prep: Prepared, train, X_full, task: str, full: dict, budget: dict) -> Prepared:
    """The task with the cut EBM in place of the full one; the terms come from the first run's record."""
    if full.get("constant"):
        return prep
    y = _binary_labels(prep, train) if prep.task in ("binary", "anomaly") else prep.y_raw
    blocks = None if prep.frame.blocks is None else prep.frame.blocks[train]
    Z, info = represent(prep, resolve_groups(prep, train), X_full, train, y[train], prep.task, blocks)
    at = {n: i for i, n in enumerate(info["_input_names"])}
    terms = [tuple(sorted(at[n] for n in c)) for c in full["columns"]]
    keep = within_budget(np.array(full["importance"]), [len(t) for t in terms], budget["parts"])
    if len(keep) != full["cut_terms"]:
        raise ValueError("other terms than in the first run")
    if len(keep) == len(terms):
        return prep
    params = cut_params(prep.cfg.estimator.params, [terms[j] for j in keep], Z.shape[1])
    return replace(prep, cfg=override(prep.cfg, **{"estimator.params": params}))


def refit_ebm(est, Z, train, test, res, keep: list[int], task: str, prep) -> np.ndarray:
    """The same EBM trained with only the kept curves and heat maps."""
    feats = est.model_.term_features_
    if len(keep) == len(feats):
        return res.pred
    kept = [tuple(int(i) for i in feats[j]) for j in keep]
    params = cut_params(est.params, kept, Z.shape[1])
    # the target the full model was trained on: some tasks set their event threshold on each training part
    y = _binary_labels(prep, train) if est.task in ("binary", "anomaly") else prep.y_raw
    y = y if est.task == "multiclass" else y.astype(float)
    cut = Estimator("ebm", est.task, params, est.seed).fit(Z[train], y[train])
    if {tuple(t) for t in cut.model_.term_features_} != set(kept):
        raise ValueError("the cut EBM has other terms than asked for")
    return cut.predict(Z[test])


# ------------------------------------------------------------------------------------------- run
def _unit(args) -> str:
    task, model, cfg, split, out = args
    r = measure(task, model, cfg, split, out)
    return f"{r['seconds']:7.1f}s {task}/{model}/{split}"


def run(a) -> None:
    out = Path(a.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    cost = json.loads(Path(a.cost).read_text()) if a.cost else {}
    models = a.models.split(",")
    failed = 0
    last = ("ebm", CUT_EBM)  # EBM needs IBA's length, and the cut EBM needs EBM's terms
    for stage in ([m for m in models if m not in last], *([m] for m in last if m in models)):
        if not stage:
            continue
        units = []
        todo = {k: c for k, c in studies(stage).items() if not a.only or k[0] in a.only.split(",")}
        first = {task: cfg for (task, _), cfg in todo.items()}
        with ProcessPoolExecutor(a.jobs) as pool:  # a task's splits are the same for every model
            count = dict(zip(first, pool.map(n_splits, first.values())))
        for (task, model), cfg in todo.items():
            for s in range(count[task]):
                f = out / f"{task}__{model}__{s}.json"
                if not (f.exists() and json.loads(f.read_text())["fingerprint"] == cfg.fingerprint()):
                    units.append((task, model, cfg, s, out))
        units.sort(key=lambda u: -cost.get(f"{u[0]}/{'ebm' if u[1] == CUT_EBM else u[1]}", 0))
        print(f"{'+'.join(stage)}: {len(units)} fits to measure", flush=True)
        with ProcessPoolExecutor(a.jobs) as pool:
            jobs = {pool.submit(_unit, u): u for u in units}
            for k, f in enumerate(as_completed(jobs)):
                u = jobs[f]
                try:
                    print(f"[{k + 1}/{len(units)}] ok {f.result()}", flush=True)
                except Exception as e:  # noqa: BLE001 - one failure must not stop the rest
                    failed += 1
                    print(f"[{k + 1}/{len(units)}] error {u[0]}/{u[1]}/{u[3]}: {e!r}", flush=True)
    print(f"done, {failed} failed", flush=True)


def n_splits(cfg) -> int:
    return len(plan_of(cfg)[0])


def check(a) -> None:
    """Every refit's development score against the one E37 stored."""
    rows = []
    for (task, model), cfg in studies(a.models.split(",")).items():
        got = scores(Path(a.out), task, model, cfg.task.kind)
        if got is None:
            continue
        metric = PRIMARY.get(cfg.task.kind, "log_loss")
        stored = [
            j["metrics"][metric]
            for p in (Path(a.selection) / task).glob(f"{model}*.json")
            if (j := json.loads(p.read_text()))["fingerprint"] == cfg.fingerprint()
        ]
        rows.append((task, model, got["pred"], stored[0] if stored else np.nan))
    df = pd.DataFrame(rows, columns=["task", "model", "refit", "stored"])
    df["off"] = (df.refit - df.stored).abs() / df.stored.abs()
    print(df.groupby("model").off.describe(percentiles=[0.5, 0.9]).to_string())
    print(df[~(df.off < 1e-6)].to_string())


def scores(out: Path, task: str, model: str, kind: str) -> dict | None:
    """The task's primary metric over all splits, for the model and (EBM) its cut versions."""
    files = sorted(out.glob(f"{task}__{model}__*.json"))
    if not files:
        return None
    recs = [json.loads(p.read_text()) for p in files]
    arrs = [np.load(p.with_suffix(".npz")) for p in files]
    metric = PRIMARY.get(kind, "log_loss")
    res = {}
    for cut in ("pred", "refit", "drop_parts", "drop_terms"):
        if cut != "pred" and model != "ebm":
            continue

        def get(z, key, cut=cut):
            return z[f"{key}|{cut}"] if f"{key}|{cut}" in z else z[f"{key}|pred"]

        if kind == "multilabel":
            keys = [r["label"] for r in recs[0]["labels"]]
            Y = np.vstack([np.column_stack([z[f"{k}|y"] for k in keys]) for z in arrs])
            P = np.vstack([np.column_stack([get(z, k) for k in keys]) for z in arrs])
            res[cut] = multilabel_metrics(Y, P)[metric]
            continue
        y = np.concatenate([z["all|y"] for z in arrs])
        P = [get(z, "all") for z in arrs]
        classes = None
        if kind == "multiclass":
            classes = recs[0]["labels"][0]["classes"]
            full = []
            for r, p in zip(recs, P):
                q = np.zeros((len(p), len(classes)))
                for j, c in enumerate(r["labels"][0]["classes"]):
                    q[:, classes.index(c)] = p[:, j]
                full.append(q)
            P = full
        res[cut] = metrics(kind, y, np.concatenate(P), classes)[metric]
    return res


def agreement(A: np.ndarray, B: np.ndarray) -> float:
    """1 - sum|A - B| / sum(|A| + |B|): 1 for the same explanation of every row, 0 when nothing agrees."""
    total = float(np.abs(A).sum() + np.abs(B).sum())
    return 1.0 - float(np.abs(A - B).sum()) / total if total > 0 else np.nan


def jaccard(a, b) -> float:
    a, b = set(a), set(b)
    return len(a & b) / len(a | b) if a | b else np.nan


def aligned(A: np.ndarray, inputs, classes, all_inputs, all_classes) -> np.ndarray:
    """rows x inputs x classes on the union of inputs and classes, zero where a model lacks one."""
    out = np.zeros((A.shape[0], len(all_inputs), len(all_classes)), dtype=np.float64)
    rows = [all_inputs.index(i) for i in inputs]
    cols = [all_classes.index(c) for c in classes] if A.shape[2] > 1 else [0]
    out[np.ix_(range(A.shape[0]), rows, cols)] = A
    return out


def mean(x) -> float:
    x = [v for v in x if v is not None and np.isfinite(v)]
    return float(np.mean(x)) if x else np.nan


def summarise(out: Path, task: str, model: str) -> dict:
    """One row per task and model: means over splits and labels, stability over pairs of splits."""
    files = sorted(out.glob(f"{task}__{model}__*.json"))
    recs = [json.loads(p.read_text()) for p in files]
    arrs = [np.load(p.with_suffix(".npz")) for p in files]
    labels = [r["label"] for r in recs[0]["labels"]]
    row = {"task": task, "model": model, "kind": recs[0]["kind"], "splits": len(recs)}
    fits = [lab for r in recs for lab in r["labels"] if not lab.get("constant")]
    for k in ("terms", "parts"):  # E17's size: added up over labels, since a reader has one model per label
        row[k] = mean([sum(lab.get(k, 0) for lab in r["labels"]) for r in recs])
    for k in ("terms90", "parts90"):
        row[k] = mean([lab.get(k) for lab in fits])
    for k in ("faithfulness", "faithfulness_weight", "top_agrees", "pair_share", "monotone_share"):
        row[k] = mean([lab.get(k) for lab in fits])
    for k in ("cut_terms", "cut_parts"):
        row[k] = mean([sum(lab.get(k, 0) for lab in r["labels"]) for r in recs]) if model == "ebm" else np.nan
    same, lits, used, used90 = [], [], [], []
    for j, lab in enumerate(labels):
        live = [(r["labels"][j], z) for r, z in zip(recs, arrs) if not r["labels"][j].get("constant")]
        if not live:
            continue
        inputs = sorted({i for r, _ in live for i in r["A_inputs"]})
        classes = sorted({c for r, _ in live for c in (r["classes"] or ["-"])})
        As = [aligned(z[f"{lab or 'all'}|A"], r["A_inputs"], r["classes"], inputs, classes) for r, z in live]
        for a, b in itertools.combinations(range(len(live)), 2):
            same.append(agreement(As[a], As[b]))
            used.append(jaccard(live[a][0]["inputs"], live[b][0]["inputs"]))
            used90.append(jaccard(live[a][0]["inputs90"], live[b][0]["inputs90"]))
            if model == "iba":
                lits.append(jaccard(live[a][0]["literals"], live[b][0]["literals"]))
    row |= {"agreement": mean(same), "same_literals": mean(lits)}
    row |= {"same_inputs": mean(used), "same_inputs90": mean(used90)}
    for cut, v in scores(out, task, model, recs[0]["kind"]).items():
        row["score" if cut == "pred" else f"score_{cut}"] = v
    return row


def gap(iba: float, other: float, kind: str) -> float:
    """E37's gap in percent, positive when IBA is better."""
    if not (np.isfinite(iba) and np.isfinite(other)) or other == 0:
        return np.nan
    return 100 * ((iba - other) if kind == "anomaly" else (other - iba)) / abs(other)


def paired(d: pd.Series) -> dict:
    """Median paired difference, 95 % bootstrap interval over tasks, two-sided Wilcoxon p."""
    from scipy.stats import wilcoxon

    d = d.dropna().to_numpy()
    rng = np.random.default_rng(SEED)
    boot = np.median(rng.choice(d, (10_000, len(d))), axis=1)
    lo, hi = np.quantile(boot, [0.025, 0.975])
    p = float(wilcoxon(d).pvalue) if np.any(d != 0) else 1.0
    return {"tasks": len(d), "median": float(np.median(d)), "low": float(lo), "high": float(hi), "p": p}


def holm(p: list[float]) -> list[float]:
    order, out, run_max = np.argsort(p), [0.0] * len(p), 0.0
    for k, i in enumerate(order):
        run_max = max(run_max, min(1.0, (len(p) - k) * p[i]))
        out[i] = run_max
    return out


def report(a) -> None:
    out = Path(a.out)
    todo = [k for k in studies(a.models.split(",")) if list(out.glob(f"{k[0]}__{k[1]}__*.json"))]
    with ProcessPoolExecutor(a.jobs) as pool:
        rows = list(pool.map(summarise, [out] * len(todo), *zip(*todo)))
    df = pd.DataFrame(rows).sort_values(["task", "model"])
    DOCS.mkdir(parents=True, exist_ok=True)
    df.round(6).to_csv(DOCS / "measures.csv", index=False)
    wide = {k: df.pivot(index="task", columns="model", values=k) for k in df.columns if k not in ("task", "model")}
    kind = df.drop_duplicates("task").set_index("task").kind
    iba, ebm = "iba", "ebm"

    def gaps(score: str) -> pd.Series:
        other = wide[score][ebm]
        return pd.Series({t: gap(wide["score"][iba][t], other[t], kind[t]) for t in other.index})

    # positive = IBA is better
    comp = {
        "length": wide["parts90"][ebm] - wide["parts90"][iba],
        "stability": wide["agreement"][iba] - wide["agreement"][ebm],
        "faithfulness": wide["faithfulness"][iba] - wide["faithfulness"][ebm],
        "accuracy_equal_length": gaps("score_refit"),
    }
    more = {
        "length_terms": wide["terms90"][ebm] - wide["terms90"][iba],
        "same_inputs90": wide["same_inputs90"][iba] - wide["same_inputs90"][ebm],
        "top_agrees": wide["top_agrees"][iba] - wide["top_agrees"][ebm],
        "accuracy_whole_ebm": gaps("score"),
        "accuracy_ebm_not_refitted_same_parts": gaps("score_drop_parts"),
        "accuracy_ebm_not_refitted_same_terms": gaps("score_drop_terms"),
    }
    tests = {k: {**paired(v), "iba_better": int((v > 0).sum()), "ties": int((v == 0).sum())} for k, v in comp.items()}
    for k, q in zip(tests, holm([t["p"] for t in tests.values()])):
        tests[k]["p_holm"] = q
        ahead = "IBA" if tests[k]["median"] > 0 else "EBM"
        tests[k]["reading"] = f"{ahead} ahead" if q < 0.05 else "not separable"
    extra = {k: {**paired(v), "iba_better": int((v > 0).sum()), "ties": int((v == 0).sum())} for k, v in more.items()}
    med = df.groupby("model").median(numeric_only=True)
    (DOCS / "tests.json").write_text(json.dumps({"primary": tests, "described": extra}, indent=1))
    med.round(4).to_csv(DOCS / "medians.csv")
    pd.DataFrame({**comp, **more}).round(6).to_csv(DOCS / "differences.csv", index_label="task")
    with pd.option_context("display.width", 200, "display.max_columns", 40):
        print(med.T.to_string())
        print(pd.DataFrame(tests).T.to_string())
        print(pd.DataFrame(extra).T.to_string())


def followup(a) -> None:
    """IBA against the EBM cut to its length: the two comparisons of the follow-up plan."""
    out = Path(a.out)
    todo = [k for k in studies([CUT_EBM]) if list(out.glob(f"{k[0]}__{CUT_EBM}__*.json"))]
    with ProcessPoolExecutor(a.jobs) as pool:
        cut = pd.DataFrame(pool.map(summarise, [out] * len(todo), *zip(*todo))).set_index("task")
    first = pd.read_csv(DOCS / "measures.csv").set_index(["model", "task"])
    iba, ebm = first.loc["iba"], first.loc["ebm"]
    cols = ["splits", "terms", "parts", "terms90", "parts90", "faithfulness", "top_agrees", "agreement", "score"]
    cut[cols].round(6).sort_index().to_csv(DOCS / "cut_ebm.csv")
    comp = {
        "faithfulness": iba.faithfulness - cut.faithfulness,
        "stability": iba.agreement - cut.agreement,
    }
    more = {
        "faithfulness_cut_minus_full": cut.faithfulness - ebm.faithfulness,
        "stability_cut_minus_full": cut.agreement - ebm.agreement,
        "length_iba_shorter_by": cut.parts90 - iba.parts90,
        "top_agrees_iba_minus_cut": iba.top_agrees - cut.top_agrees,
    }
    both = {k: {**paired(v), "above_0": int((v > 0).sum()), "ties": int((v == 0).sum())} for k, v in comp.items()}
    for t, q in zip(both.values(), holm([t["p"] for t in both.values()])):
        t["p_holm"] = q
        t["reading"] = f"{'IBA' if t['median'] > 0 else 'cut EBM'} ahead" if q < 0.05 else "not separable"
    extra = {k: {**paired(v), "above_0": int((v > 0).sum()), "ties": int((v == 0).sum())} for k, v in more.items()}
    (DOCS / "cut_ebm_tests.json").write_text(json.dumps({"primary": both, "described": extra}, indent=1))
    print(pd.DataFrame({"iba": iba[cols].median(), "cut": cut[cols].median(), "ebm": ebm[cols].median()}).to_string())
    print(pd.DataFrame(both).T.to_string())
    print(pd.DataFrame(extra).T.to_string())


def main() -> None:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name, fn in (("run", run), ("check", check), ("report", report), ("followup", followup)):
        p = sub.add_parser(name)
        p.add_argument("out")
        p.add_argument("--models", default=",".join(MODELS))
        p.set_defaults(fn=fn)
        if name != "check":
            p.add_argument("--jobs", type=int, default=4)
        if name == "run":
            p.add_argument("--only", default="")
            p.add_argument("--cost", default="", help="json of seconds per task/model: the slowest start first")
        if name == "check":
            p.add_argument("selection")
    a = ap.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
