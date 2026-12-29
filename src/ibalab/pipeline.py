"""Running a study: every split learns everything from its own training rows only.

prepare(cfg)            load the source, build the target and the transformed design matrix
run_split(...)          groups -> predicates -> formula (init + search) -> estimator -> predictions
run_study(cfg)          all development (or confirmation) splits, predictions and metrics
"""

from __future__ import annotations

import os
import time
from dataclasses import dataclass, field
from typing import Any

import numpy as np
import pandas as pd

from .algebra import PredicateScaler
from .config import StudyConfig, TransformConfig, override
from .data.frame import Frame
from .data.sources import load
from .embeddings import EmbeddingPredicates
from .estimators import Estimator, quick_loss, shared_quick_loss
from .evaluation import (
    PRIMARY,
    extra_metrics,
    grouped,
    holdout_mask,
    inner_folds,
    metrics,
    multilabel_metrics,
    pointwise_loss,
    splits,
    stratified,
)
from .features import TIME_TRANSFORMS, build_design, transform_of
from .formula import (
    PredicateSpace,
    correlation_init,
    correlation_init_shared,
    empty_solution,
    limit,
    literal_limits,
    n_literals,
    random_solution,
)
from .grouping import auto_groups
from .search import Fitness, abc, differential_evolution, pso, random_search


@dataclass
class Prepared:
    cfg: StudyConfig
    frame: Frame
    task: str
    y_raw: np.ndarray  # numeric or class labels; NaN rows are not eligible
    X: pd.DataFrame  # transformed design matrix (all rows)
    origin: dict[str, str]  # design column -> base column
    rows: np.ndarray  # eligible rows
    naive: np.ndarray | None
    purge: int


def _target(frame: Frame, cfg: StudyConfig) -> tuple[np.ndarray, np.ndarray | None]:
    t = cfg.task
    col = t.target or frame.targets.get(t.kind) or frame.targets.get("binary")
    if col is None or col not in frame.df.columns:
        raise KeyError(f"no target column for task {t.kind!r}; available: {frame.targets}")
    s = frame.df[col]
    naive_col = frame.meta.get(f"naive_{t.kind}") if isinstance(frame.meta, dict) else None
    naive = frame.df[naive_col].to_numpy(float) if naive_col else None
    if t.horizon:
        g = frame.entities if frame.entities is not None else frame.blocks
        g = g if g is not None else np.zeros(len(s))
        fut = s.groupby(g, sort=False).shift(-t.horizon)
        if t.target_transform == "change":
            fut = fut - s
            naive = np.zeros(len(s))
        elif naive is None and t.kind == "regression":
            naive = s.to_numpy(float)  # persistence
        s = fut
    if t.kind in ("regression",) or t.threshold_quantile is not None:
        return pd.to_numeric(s, errors="coerce").to_numpy(float), naive
    return s.to_numpy(), naive


def prepare(cfg: StudyConfig, frame: Frame | None = None) -> Prepared:
    frame = frame if frame is not None else load(cfg.data.source, **cfg.data.params)
    if cfg.data.max_rows and len(frame) > cfg.data.max_rows:
        n = cfg.data.max_rows
        frame = frame.subset(
            np.arange(len(frame) - n, len(frame))
            if frame.time_series
            else np.sort(np.random.default_rng(cfg.evaluation.seed).choice(len(frame), n, replace=False))
        )
    y_raw, naive = _target(frame, cfg)
    base_group = {c: g for g, cols in frame.groups.items() for c in cols}
    tcfg = cfg.transforms
    if tcfg.select == "auto":  # build every candidate column once; each split then picks per group
        union = list(dict.fromkeys(t for c in candidates(cfg, frame) for t in c))
        tcfg = TransformConfig(default=union, windows=tcfg.windows, lags=tcfg.lags)
    within = frame.entities if frame.entities is not None else frame.blocks  # transformations never cross these
    X, origin = build_design(frame.df, frame.features, tcfg, base_group, within, frame.time_series)
    ok = pd.notna(y_raw) if y_raw.dtype == object else np.isfinite(y_raw.astype(float))
    rows = np.flatnonzero(ok)
    purge = int(frame.label_span + cfg.task.horizon)
    return Prepared(cfg, frame, cfg.task.kind, y_raw, X, origin, rows, naive, purge)


# ----------------------------------------------------------------------------- one split
def resolve_groups(prep: Prepared, train: np.ndarray) -> dict[str, list[str]]:
    """Base-column groups for this split (auto groups are clustered on the training rows)."""
    g = prep.cfg.groups
    feats = prep.frame.features
    if g.mode == "source":
        groups = dict(prep.frame.groups)
    elif g.mode == "manual":
        groups = {k: [c for c in v if c in feats] for k, v in g.manual.items()}
    elif not feats:  # only embeddings (images): they are their own groups
        groups = {}
    elif g.mode == "single":
        groups = {"all": list(feats)}
    elif g.mode == "none":
        groups = {c: [c] for c in feats}
        for u, cols in prep.frame.units.items():  # a categorical's levels are one variable
            for c in cols:
                groups.pop(c, None)
            groups[u] = list(cols)
    else:
        base = prep.frame.df[feats].iloc[train]
        base = base.loc[:, base.std() > 0]
        groups = auto_groups(
            base, g.method, g.k, tuple(g.k_range), g.max_group_size, prep.cfg.iba.seed, prep.cfg.iba.stable_ties
        )
        groups = keep_units(groups, prep.frame.units)
    if g.include:
        groups = {k: v for k, v in groups.items() if k in g.include}
    groups = {k: v for k, v in groups.items() if k not in g.exclude and v}
    return groups


def keep_units(groups: dict[str, list[str]], units: dict[str, list[str]]) -> dict[str, list[str]]:
    """Clustering may split a categorical's level indicators: they all join the group that holds most of them
    (the first such group on a tie), so a categorical is one variable in one group."""
    if not units:
        return groups
    out = {k: list(v) for k, v in groups.items()}
    for cols in units.values():
        present = set(cols)
        counts = {k: sum(c in present for c in v) for k, v in out.items()}
        if not any(counts.values()):
            continue
        home = max(out, key=lambda k: counts[k])  # max keeps the first of equal counts
        for k in out:
            out[k] = [c for c in out[k] if c not in present] if k != home else out[k]
        out[home] += [c for c in cols if c not in out[home] and c in {x for v in groups.values() for x in v}]
    return {k: v for k, v in out.items() if v}


def _binary_labels(prep: Prepared, train: np.ndarray) -> np.ndarray:
    q = prep.cfg.task.threshold_quantile
    if q is None:
        return prep.y_raw.astype(float)
    thr = np.nanquantile(prep.y_raw[train].astype(float), q)
    return (prep.y_raw.astype(float) > thr).astype(float)


@dataclass
class SplitResult:
    test: np.ndarray
    pred: np.ndarray
    y: np.ndarray
    info: dict[str, Any] = field(default_factory=dict)


def _impute(X: pd.DataFrame, train: np.ndarray) -> np.ndarray:
    med = X.iloc[train].median()
    return X.fillna(med).fillna(0.0).to_numpy(np.float64)


def _embedding_blocks(prep: Prepared, train, y_train, task) -> list[tuple[str, np.ndarray, list[str]]]:
    cfg = prep.cfg
    out = []
    if cfg.embeddings.mode == "exclude":
        return out
    for name, E in prep.frame.embeddings.items():
        if f"emb:{name}" in cfg.groups.exclude or (cfg.groups.include and f"emb:{name}" not in cfg.groups.include):
            continue
        modes = cfg.embeddings.block_modes.get(name, cfg.embeddings.mode).split("+")
        for mode in modes:
            ep = EmbeddingPredicates(
                mode,
                cfg.embeddings.n_components,
                task,
                cfg.iba.seed,
                probe=cfg.embeddings.probe,
                blocks=None if prep.frame.blocks is None else prep.frame.blocks[train],
                time_series=prep.frame.time_series,
            )
            P_tr = ep.fit_transform(E[train], y_train)
            P = ep.transform(E)
            P[train] = P_tr  # training rows keep their out-of-fold (probe) values
            gname = f"emb:{name}" if len(modes) == 1 else f"emb:{name}:{mode}"
            size = cfg.embeddings.group_size
            if size and P.shape[1] > size:
                for i, j in enumerate(range(0, P.shape[1], size), 1):
                    out.append((f"{gname}:{i}", P[:, j : j + size], ep.names_[j : j + size]))
            else:
                out.append((gname, P, ep.names_))
    return out


def candidates(cfg: StudyConfig, frame: Frame) -> list[list[str]]:
    """Candidate recipes for automatic selection; time-based ones only for time-ordered data."""
    timed = frame.time_series and frame.time_features
    out = [c for c in cfg.transforms.candidates if timed or not set(c) & TIME_TRANSFORMS]
    return out or [["raw"]]


def with_about(
    prep: Prepared, space: PredicateSpace, X_full: np.ndarray, train: np.ndarray, in_class
) -> PredicateSpace:
    """Add an "about" predicate for every untransformed variable: a Gaussian membership around the class's
    median, with the class's robust spread (both from training rows of the class only). It reads
    "rainfall about 202" and stays a graded attribute in [0, 1], so the algebra on top is unchanged."""
    cols = {c: i for i, c in enumerate(prep.X.columns)}
    eps = 0.01
    P, names, members = [space.P], list(space.names), [list(m) for m in space.members]
    k = space.P.shape[1]
    for g, m in enumerate(space.members):
        for j in m:
            name = space.names[j]
            if name not in cols or transform_of(name) != "raw" or is_indicator(prep, name):
                continue
            x = X_full[:, cols[name]]
            xc = x[train][np.asarray(in_class)]
            if len(xc) < 3:
                continue
            mu = float(np.median(xc))
            q75, q25 = np.percentile(xc, [75, 25])
            s = max((q75 - q25) / 1.349, 0.5 * float(np.std(xc)), 1e-6 * (abs(mu) + 1.0))
            z2 = ((x - mu) / s) ** 2
            m = 1.0 / (1.0 + z2) if prep.cfg.iba.about_shape == "cauchy" else np.exp(-0.5 * z2)
            P.append(np.clip(m, eps, 1 - eps)[:, None])
            names.append(f"{name} about {mu:.3g}")
            members[g].append(k)
            k += 1
    return PredicateSpace(np.hstack(P), names, space.groups, members, refit=space.refit)


def _best_split(x: np.ndarray, y: np.ndarray, min_leaf: int) -> tuple[float, float] | None:
    """The cut point of ``x`` that most reduces the squared error of ``y`` (variance for a number, Gini for 0/1),
    among the training values' 5 %, 7.5 %, ..., 95 % quantiles, and the share of rows at or below it."""
    order = np.argsort(x, kind="stable")
    xs, ys = x[order], y[order].astype(np.float64)
    n = len(xs)
    cs, cs2 = np.cumsum(ys), np.cumsum(ys**2)
    best = None
    for t in np.unique(np.quantile(xs, np.linspace(0.05, 0.95, 37))):
        k = int(np.searchsorted(xs, t, side="right"))
        if k < min_leaf or n - k < min_leaf:
            continue
        sse = cs2[k - 1] - cs[k - 1] ** 2 / k + (cs2[-1] - cs2[k - 1]) - (cs[-1] - cs[k - 1]) ** 2 / (n - k)
        if best is None or sse < best[0]:
            best = (sse, k)
    if best is None:
        return None
    k = best[1]
    return float(0.5 * (xs[k - 1] + xs[k])), k / n


def with_thresholds(
    prep: Prepared, space: PredicateSpace, X_full: np.ndarray, train: np.ndarray, y_train: np.ndarray
) -> PredicateSpace:
    """ "x above t" attributes: a soft step at the cut point t of each variable that best separates the target on the
    training rows (as a decision stump would choose it; ``y_train`` a number or 0/1), rising from 0.1 to 0.9 across
    the 10 % of training rows around t. ``iba.thresholds: add`` puts them next to "x high", ``replace`` instead of it.
    t is rounded to three significant digits, so the statement says exactly what is computed."""
    mode = prep.cfg.iba.thresholds
    cols = {c: i for i, c in enumerate(prep.X.columns)}
    P, names, members, refit = [space.P], list(space.names), [], list(space.refit or [])
    k = space.P.shape[1]
    y = np.asarray(y_train, dtype=np.float64)
    for m in space.members:
        out = []
        for j in m:
            name = space.names[j]
            if name not in cols or is_indicator(prep, name):  # "about", embeddings and categorical levels stay
                out.append(j)
                continue
            x = X_full[:, cols[name]]
            if prep.cfg.iba.cuts > 1 or prep.cfg.iba.cut_rounding == "spread":
                new = threshold_columns(x, train, y, int(prep.cfg.iba.cuts), prep.cfg.iba.cut_rounding)
                if mode == "add" or not new:
                    out.append(j)
                for text, values in new:
                    P.append(values[:, None])
                    names.append(f"{name} above {text}")
                    out.append(k)
                    k += 1
                continue
            col = threshold_column(x, train, y)
            if col is None:
                out.append(j)
                continue
            t, values = col
            P.append(values[:, None])
            refit.append((k, x))
            names.append(f"{name} above {t:g}")
            if mode == "add":
                out.append(j)
            out.append(k)
            k += 1
        members.append(out)
    return PredicateSpace(np.hstack(P), names, space.groups, members, refit=refit)


def threshold_column(x: np.ndarray, rows: np.ndarray, y: np.ndarray) -> tuple[float, np.ndarray] | None:
    """The cut point t of ``x`` chosen on ``rows`` (``y`` given for those rows) and the soft step "x above t" on all
    rows, rising from 0.1 to 0.9 across the 10 % of those rows around t; None when no cut separates the target."""
    eps = 0.01
    cut = _best_split(x[rows], y, max(5, len(rows) // 200))
    if cut is None:
        return None
    t = float(f"{cut[0]:.3g}")
    lo, hi = np.quantile(x[rows], [max(cut[1] - 0.05, 0.0), min(cut[1] + 0.05, 1.0)])
    s = (hi - lo) / (2 * np.log(9.0))
    if not s > 0:
        s = max(0.05 * float(np.std(x[rows])), 1e-9)
    z = np.clip((x - t) / s, -50, 50)
    return t, np.clip(1.0 / (1.0 + np.exp(-z)), eps, 1 - eps)


def cut_points(x: np.ndarray, y: np.ndarray, k: int, min_leaf: int) -> list[float]:
    """Up to ``k`` cut points of ``x``, in the order found: each splits one of the current intervals where that most
    reduces the squared error of ``y`` (a regression tree on one variable, grown best split first)."""

    def candidate(rows):
        cut = _best_split(x[rows], y[rows], min_leaf) if len(rows) >= 2 * min_leaf else None
        if cut is None:
            return None
        low = x[rows] <= cut[0]
        a, b = rows[low], rows[~low]
        if not len(a) or not len(b):
            return None
        gain = float(np.sum((y[rows] - y[rows].mean()) ** 2) - sum(np.sum((y[r] - y[r].mean()) ** 2) for r in (a, b)))
        return (gain, cut[0], a, b) if gain > 0 else None

    found, open_ = [], [candidate(np.arange(len(x)))]
    while len(found) < k and any(open_):
        i = max((i for i, c in enumerate(open_) if c), key=lambda i: open_[i][0])
        _, t, a, b = open_.pop(i)
        found.append(t)
        open_ += [candidate(a), candidate(b)]
    return found


def spread_text(v: float, x: np.ndarray) -> str:
    """``v`` rounded to a power of ten at most about 1 % of the spread (5 % to 95 %) of ``x``, as text."""
    lo, hi = np.quantile(x, [0.05, 0.95])
    width = float(hi - lo) or float(np.std(x)) or 1.0
    digits = int(np.ceil(-np.log10(0.02 * width)))
    return f"{round(float(v), digits):.12g}"


def threshold_columns(x: np.ndarray, rows: np.ndarray, y: np.ndarray, k: int, rounding: str):
    """The texts and soft steps of up to ``k`` cut points of ``x`` chosen on ``rows`` (``iba.cuts``)."""
    out = {}
    for t in cut_points(x[rows], y, k, max(5, len(rows) // 200)):
        text = spread_text(t, x[rows]) if rounding == "spread" else f"{float(f'{t:.3g}'):g}"
        if text not in out:
            out[text] = threshold_at(x, rows, float(text))
    return list(out.items())


def with_about_levels(
    prep: Prepared, space: PredicateSpace, X_full: np.ndarray, train: np.ndarray, y_train: np.ndarray
) -> PredicateSpace:
    """The attributes "x about v" for a numeric target: the membership of :func:`with_about` around the variable's
    typical value among the training rows in each of ``iba.about_levels`` levels of the target (equal shares of the
    rows, ties kept together), for raw variables and their rolling means."""
    n = int(prep.cfg.iba.about_levels)
    y = np.asarray(y_train, dtype=np.float64)
    level = np.searchsorted(np.quantile(y, np.arange(1, n) / n), y, side="right")
    cols = {c: i for i, c in enumerate(prep.X.columns)}
    P, names, members = [space.P], list(space.names), []
    k = space.P.shape[1]
    for m in space.members:
        out = list(m)
        for j in m:
            name = space.names[j]
            if name not in cols or transform_of(name) not in ("raw", "rolling_mean") or is_indicator(prep, name):
                continue
            x = X_full[:, cols[name]]
            seen = set()
            for lev in np.unique(level):
                xc = x[train][level == lev]
                if len(xc) < 3:
                    continue
                mu, s = _typical(xc)
                text = spread_text(mu, x[train])
                if text in seen:
                    continue
                seen.add(text)
                P.append(_membership((x - float(text)) / s, prep.cfg.iba.about_shape)[:, None])
                names.append(f"{name} about {text}")
                out.append(k)
                k += 1
        members.append(out)
    return PredicateSpace(np.hstack(P), names, space.groups, members, refit=space.refit)


def _typical(xc: np.ndarray) -> tuple[float, float]:
    """Median and robust spread, as in :func:`with_about`."""
    mu = float(np.median(xc))
    q75, q25 = np.percentile(xc, [75, 25])
    return mu, max((q75 - q25) / 1.349, 0.5 * float(np.std(xc)), 1e-6 * (abs(mu) + 1.0))


def _membership(z: np.ndarray, shape: str, eps: float = 0.01) -> np.ndarray:
    return np.clip(1.0 / (1.0 + z**2) if shape == "cauchy" else np.exp(-0.5 * z**2), eps, 1 - eps)


def threshold_at(x: np.ndarray, rows: np.ndarray, t: float) -> np.ndarray:
    """The soft step "x above t" at a given cut point t, its width measured on ``rows`` as in
    :func:`threshold_column`: rising from 0.1 to 0.9 across the 10 % of those rows around t."""
    eps = 0.01
    q = float(np.mean(x[rows] <= t))
    lo, hi = np.quantile(x[rows], [max(q - 0.05, 0.0), min(q + 0.05, 1.0)])
    s = (hi - lo) / (2 * np.log(9.0))
    if not s > 0:
        s = max(0.05 * float(np.std(x[rows])), 1e-9)
    z = np.clip((x - t) / s, -50, 50)
    return np.clip(1.0 / (1.0 + np.exp(-z)), eps, 1 - eps)


def fixed_space(
    prep: Prepared, space: PredicateSpace, X_full: np.ndarray, train: np.ndarray, formula: dict
) -> tuple[PredicateSpace, tuple]:
    """The statements of ``formula`` (another fit's ``formula_dict``) on this data, as they are: each literal is a
    predicate of ``space`` (the attributes scaled on these training rows) or "x above t" with t kept and the step's
    width measured on these training rows. A literal this data cannot form is an error, never dropped."""
    cols = {c: i for i, c in enumerate(prep.X.columns)}
    have = {n: j for j, n in enumerate(space.names)}
    P, names, index = [], [], {}

    def column(name: str) -> int:
        if name in index:
            return index[name]
        if name in have:
            v = space.P[:, have[name]]
        elif " above " in name and name.split(" above ", 1)[0] in cols:
            base, t = name.split(" above ", 1)
            v = threshold_at(X_full[:, cols[base]], train, float(t))
        else:
            raise ValueError(f"iba.fixed_statements: this data has no attribute {name!r}")
        index[name] = len(names)
        names.append(name)
        P.append(v)
        return index[name]

    groups, members, sol = [], [], []
    for gname, spec in formula.items():
        lits = [(column(n), True) for n in spec.get("asserted", [])] + [
            (column(n), False) for n in spec.get("negated", [])
        ]
        if not lits:
            continue
        m = sorted({j for j, _ in lits})
        local = {j: k for k, j in enumerate(m)}
        groups.append(gname)
        members.append(m)
        sol.append(frozenset((local[j], pos) for j, pos in lits))
    Pm = np.column_stack(P) if P else np.zeros((len(X_full), 0))
    return PredicateSpace(Pm, names, groups, members), tuple(sol)


def fold_matrices(space: PredicateSpace, train: np.ndarray, y_train, folds) -> list[np.ndarray] | None:
    """E33: one predicate matrix of the training rows per inner fold, with every "x above t" cut again on that
    fold's own training part, so the fold that scores a formula never saw the labels that chose its cut."""
    if not space.refit:
        return None
    base = space.P[train]
    y = np.asarray(y_train, dtype=np.float64)
    out = []
    for tr, _va in folds:
        Pf = base.copy()
        for k, x in space.refit:
            col = threshold_column(x, train[tr], y[tr])
            if col is not None:
                Pf[:, k] = col[1][train]
        out.append(Pf)
    return out


def select_transforms(prep: Prepared, groups, X_full, train, y_train, task, blocks_train):
    """Per group, the candidate recipe whose correlation-chosen formula has the lowest inner-fold loss on the
    training rows (a simpler recipe is kept unless a richer one lowers the loss by more than 0.5%).
    Returns the allowed design columns and the choice per group."""
    cols = list(prep.X.columns)
    folds = _inner(prep, train, y_train, task, blocks_train)
    loss = quick_loss(task)
    allowed, choice = set(), {}
    for gname, base_cols in groups.items():
        best = None
        for recipe in candidates(prep.cfg, prep.frame):
            idx = [i for i, c in enumerate(cols) if prep.origin[c] in base_cols and transform_of(c) in recipe]
            if not idx:
                continue
            sc = PredicateScaler(prep.cfg.iba.scaler, crisp=crisp_mask(prep, [cols[i] for i in idx]))
            sc.fit(X_full[np.ix_(train, idx)])
            space = PredicateSpace(
                sc.transform(X_full[np.ix_(train, idx)]), [cols[i] for i in idx], [gname], [list(range(len(idx)))]
            ).with_copula(prep.cfg.iba.tnorm)
            lim = group_limits(prep, space)
            sol = correlation_init(space, y_train, task, lim, prep.cfg.iba.tnorm)
            fit = Fitness(space, y_train, folds, loss, prep.cfg.iba.tnorm, prep.cfg.iba.literal_penalty)
            if prep.cfg.iba.search_link:
                fit.link, fit.floor = prep.cfg.iba.link, prep.cfg.iba.link_floor
            value = fit(sol)
            if best is None or value < best[0] * (1 - 0.005):
                best = (value, recipe, idx)
        if best is not None:
            allowed.update(cols[i] for i in best[2])
            choice[gname] = best[1]
    return allowed, choice


def _inner(prep: Prepared, train, y_train, task, blocks_train):
    return inner_folds(
        len(train),
        time_series=prep.frame.time_series and blocks_train is None,
        blocks=blocks_train,
        y=y_train if task != "regression" else None,
        n_splits=prep.cfg.evaluation.inner_splits,
        purge=prep.purge,
        seed=prep.cfg.iba.seed,
    )


def is_indicator(prep: Prepared, column: str) -> bool:
    """A design column made from a categorical level's 0/1 indicator (any transformation of it)."""
    return bool(prep.frame.units) and prep.origin.get(column, column) in prep.frame.indicators()


def crisp_mask(prep: Prepared, columns: list[str]) -> np.ndarray | None:
    """Columns that stay 0/1 truth values: a level's indicator and its lags."""
    if not prep.frame.units:
        return None
    return np.array([is_indicator(prep, c) and transform_of(c) in ("raw", "lag") for c in columns])


def build_space(prep: Prepared, groups, X_full: np.ndarray, train, y_train, task, allowed=None) -> PredicateSpace:
    cols = list(prep.X.columns)
    blocks_P, names, gnames, members = [], [], [], []
    start = 0
    for gname, base_cols in groups.items():
        idx = [i for i, c in enumerate(cols) if prep.origin[c] in base_cols and (allowed is None or c in allowed)]
        if not idx:
            continue
        sc = PredicateScaler(prep.cfg.iba.scaler, crisp=crisp_mask(prep, [cols[i] for i in idx]))
        sc.fit(X_full[np.ix_(train, idx)])
        blocks_P.append(sc.transform(X_full[:, idx]))
        names += [cols[i] for i in idx]
        gnames.append(gname)
        members.append(list(range(start, start + len(idx))))
        start += len(idx)
    for gname, P, pnames in _embedding_blocks(prep, train, y_train, task):
        blocks_P.append(P)
        names += [f"{gname}:{n}" for n in pnames]
        gnames.append(gname)
        members.append(list(range(start, start + P.shape[1])))
        start += P.shape[1]
    P = np.hstack(blocks_P) if blocks_P else np.zeros((len(X_full), 0))
    return PredicateSpace(P, names, gnames, members)


def group_limits(prep: Prepared, space: PredicateSpace):
    """``iba.max_literals`` as a number, or per-group limits from a rule on each group's distinct variables."""
    rule = prep.cfg.iba.max_literals
    if not isinstance(rule, str):
        return int(rule)
    unit = {c: u for u, cols in prep.frame.units.items() for c in cols}  # a categorical counts once

    def var(name: str) -> str:
        base = prep.origin.get(name, name)
        return unit.get(base, base)

    sizes = [len({var(space.names[i]) for i in m}) for m in space.members]
    return literal_limits(rule, sizes)


def _choose_one(
    prep: Prepared,
    space: PredicateSpace,
    train: np.ndarray,
    y_train: np.ndarray,
    task: str,
    blocks_train,
    seed: int | None = None,
) -> tuple[tuple, dict]:
    """One formula from the training rows ``train``: the start (``iba.init``), then the search (``iba.search``).
    ``y_train`` may hold several labels (columns): the formula is then shared by all of them."""
    cfg = prep.cfg.iba
    seed = cfg.seed if seed is None else seed
    multi = np.ndim(y_train) == 2
    tr_space = PredicateSpace(space.P[train], space.names, space.groups, space.members, space.extra, space.gp)
    rng = np.random.default_rng(seed)
    max_lit = group_limits(prep, space)
    if cfg.init == "correlation" and multi:
        start = correlation_init_shared(tr_space, y_train, max_lit, cfg.tnorm)
    elif cfg.init == "correlation":
        start = correlation_init(tr_space, y_train, task, max_lit, cfg.tnorm)
    elif cfg.init == "random":
        start = random_solution(tr_space, rng, max_lit)
    elif cfg.init == "empty":
        start = empty_solution(tr_space)
    elif cfg.init in ("manual", "llm"):
        formula = cfg.manual_formula
        if cfg.init == "llm":
            import yaml

            formula = yaml.safe_load(open(cfg.llm_formula_file, encoding="utf-8"))["formula"]
        start = tr_space.from_dict(formula, prep.origin)
    else:
        raise ValueError(cfg.init)
    info = {"start": tr_space.describe(start), "evaluations": 0}
    if cfg.search == "none":
        return start, info
    strat = (y_train.sum(1) if multi else y_train) if task != "regression" else None
    folds = inner_folds(
        len(train),
        time_series=prep.frame.time_series and blocks_train is None,
        blocks=blocks_train,
        y=strat,
        n_splits=prep.cfg.evaluation.inner_splits,
        purge=prep.purge,
        seed=seed,
    )
    loss = shared_quick_loss() if multi else quick_loss(task)
    fit = Fitness(tr_space, y_train, folds, loss, cfg.tnorm, cfg.literal_penalty)
    if cfg.search_link:
        fit.link, fit.floor = cfg.link, cfg.link_floor
    fit.unique = bool(cfg.unique_statements)
    if cfg.fold_safe and not multi:
        fit.fold_P = fold_matrices(space, train, y_train, folds)
    mode = "spread" if cfg.init == "random" else "anchored"
    if cfg.search == "abc":
        best = abc(fit, start, cfg.budget, rng, max_lit, cfg.colony, start_mode=mode)
    elif cfg.search == "pso":
        best = pso(fit, start, cfg.budget, rng, max_lit, cfg.colony, start_mode=mode)
    elif cfg.search == "de":
        best = differential_evolution(fit, start, cfg.budget, rng, max_lit, cfg.colony, start_mode=mode)
    else:
        best = random_search(fit, start, cfg.budget, rng, max_lit)
    if cfg.unique_statements:
        from .search import unique_statements

        best = unique_statements(tr_space, best)
    info.update(
        evaluations=fit.n_evals,
        start_fitness=fit(start),
        best_fitness=fit(best),
        history=fit.history[-1:] if fit.history else [],
        _history=list(fit.history),
    )
    return best, info


def consensus_parts(prep: Prepared, n: int, y_train, task: str, blocks_train, k: int) -> list[np.ndarray]:
    """``k`` parts of the training positions 0..n-1, each leaving one k-th out: whole blocks (people, experiments),
    contiguous periods for time series, stratified folds otherwise."""
    rows = np.arange(n)
    if blocks_train is not None and len(np.unique(blocks_train)) >= 2:
        return [tr for tr, _ in grouped(rows, blocks_train, k)]
    if prep.frame.time_series:
        return [np.concatenate([c for j, c in enumerate(np.array_split(rows, k)) if j != i]) for i in range(k)]
    y = None if task == "regression" else (y_train.sum(1) if np.ndim(y_train) == 2 else y_train)
    return [tr for tr, _ in stratified(rows, y, k, 1, prep.cfg.evaluation.seed)]


def vote(sols: list[tuple], space: PredicateSpace, max_lit, share: float) -> tuple:
    """Consensus of several formulas: a group's statement is kept when it is chosen in at least ``share`` of them,
    with the literals chosen at least that often (the most frequent one when none is), up to the literal limit."""
    need = share * len(sols)
    out = []
    for g in range(len(space.groups)):
        chosen = [s[g] for s in sols if s[g] is not None]
        if len(chosen) < need or not chosen:
            out.append(None)
            continue
        counts: dict = {}
        for lits in chosen:
            for lit in lits:
                counts[lit] = counts.get(lit, 0) + 1
        ranked = sorted(counts, key=lambda lit: (-counts[lit], lit[0], not lit[1]))
        keep, used = [], set()
        for lit in ranked:
            if counts[lit] >= need and lit[0] not in used:  # never "x" and "NOT x" together
                keep.append(lit)
                used.add(lit[0])
        out.append(frozenset(keep[: limit(max_lit, g)] or ranked[:1]))
    return tuple(out)


def choose_formula(
    prep: Prepared, space: PredicateSpace, train: np.ndarray, y_train: np.ndarray, task: str, blocks_train
) -> tuple[tuple, dict]:
    """The formula for one training set: :func:`_choose_one` on all rows, or with ``iba.consensus`` the vote of
    formulas chosen on parts of the rows (stability selection)."""
    cfg = prep.cfg.iba
    if cfg.consensus < 2:
        return _choose_one(prep, space, train, y_train, task, blocks_train)
    parts = consensus_parts(prep, len(train), y_train, task, blocks_train, cfg.consensus)
    sols, evals = [], 0
    for b, keep in enumerate(parts):
        blocks_b = None if blocks_train is None else blocks_train[keep]
        sol_b, info_b = _choose_one(prep, space, train[keep], y_train[keep], task, blocks_b, cfg.seed * 1000 + b)
        sols.append(sol_b)
        evals += info_b.get("evaluations", 0)
    sol = vote(sols, space, group_limits(prep, space), cfg.consensus_share)
    agree = [_jaccard(_lits(s), _lits(sol)) for s in sols]
    info = {
        "start": space.describe(sol),
        "evaluations": evals,
        "consensus": {"parts": len(parts), "share": cfg.consensus_share, "agreement": round(float(np.mean(agree)), 3)},
    }
    return sol, info


def select_statements(
    prep: Prepared, base: PredicateSpace, train: np.ndarray, y_train: np.ndarray, task: str, blocks_train
) -> tuple[PredicateSpace, tuple, dict]:
    """The statements for one training set and the space they live in: ``iba.statements`` slots per group filled by
    :func:`choose_formula` (``iba.selection: search``), or the statements a sparse fit picks from many candidates
    (``iba.selection: sparse``, see :mod:`ibalab.sparse`)."""
    cfg = prep.cfg.iba
    if cfg.selection != "sparse":
        space = base.with_statements(cfg.statements)
        sol, info = choose_formula(prep, space, train, y_train, task, blocks_train)
        if cfg.add_statements and not np.issubdtype(np.asarray(y_train).dtype, np.number):
            info["grown"] = {"skipped": "growth needs a number or 0/1 to fit: use iba.per_class for multiclass"}
        elif cfg.add_statements:
            from .sparse import grow, statement_pairs

            folds = _inner(prep, train, y_train, task, blocks_train)
            fold_P = fold_matrices(space, train, y_train, folds) if cfg.fold_safe and np.ndim(y_train) == 1 else None
            pairs, weights = [], {}
            if cfg.statement_pairs:
                space, pairs, weights, fold_P = statement_pairs(space, sol, cfg.tnorm, fold_P)
            space, sol, ginfo = grow(
                space,
                sol,
                train,
                y_train,
                task,
                folds,
                max_lit=group_limits(prep, base),
                tnorm=cfg.tnorm,
                link=cfg.link,
                floor=cfg.link_floor,
                cross=int(cfg.cross_groups),
                add=int(cfg.add_statements) if int(cfg.add_statements) >= 0 else len(base.groups),
                literal_penalty=cfg.literal_penalty,
                groups_space=base,
                min_gain=cfg.add_min_gain,
                rule=cfg.add_rule,
                fold_slack=int(cfg.add_fold_slack),
                extra_candidates=pairs,
                literal_weights=weights,
                fold_P=fold_P,
            )
            info["grown"] = ginfo
        return space, sol, info
    from .sparse import select

    folds = _inner(prep, train, y_train, task, blocks_train)
    space, sol, info = select(
        base,
        train,
        y_train,
        task,
        folds,
        max_lit=group_limits(prep, base),
        tnorm=cfg.tnorm,
        link=cfg.link,
        floor=cfg.link_floor,
        cross=int(cfg.cross_groups),
        max_statements=int(cfg.max_statements),
        literal_penalty=cfg.literal_penalty,
        choice=cfg.sparse_choice,
    )
    info["start"] = space.describe(sol)
    return space, sol, info


def _lits(sol: tuple) -> set:
    return {(g, lit) for g, lits in enumerate(sol) if lits for lit in lits}


def _jaccard(a: set, b: set) -> float:
    return len(a & b) / len(a | b) if a | b else 1.0


def represent(prep: Prepared, groups, X_full, train, y_train, task, blocks_train) -> tuple[np.ndarray, dict]:
    """Features for every row (fitted on ``train``) and a description of the representation."""
    rep = prep.cfg.iba.representation
    cols = list(prep.X.columns)
    if rep == "iba":
        allowed, tchoice = None, None
        if prep.cfg.transforms.select == "auto" and not prep.cfg.iba.fixed_statements:
            # carried-over statements name their own derived columns, so every one is kept for them
            allowed, tchoice = select_transforms(prep, groups, X_full, train, y_train, task, blocks_train)
        space = build_space(prep, groups, X_full, train, y_train, task, allowed)
        if prep.cfg.iba.fixed_statements:
            fspace, fsol = fixed_space(prep, space, X_full, train, prep.cfg.iba.fixed_statements)
            return fspace.features(fsol, prep.cfg.iba.tnorm), {
                "formula": fspace.describe(fsol),
                "formula_dict": fspace.to_dict(fsol),
                "feature_names": list(fspace.groups),
                "n_literals": n_literals(fsol),
                "groups": groups,
                "transforms": tchoice,
                "carried_over": True,
                "_space": fspace,
                "_solution": fsol,
            }
        if task == "multiclass" and prep.cfg.iba.per_class:
            Zs, formulas, sols, spaces = [], {}, {}, {}
            classes = list(np.unique(y_train))
            thr = prep.cfg.iba.thresholds != "off"
            cbase = {}
            for c in classes:
                sc = with_thresholds(prep, space, X_full, train, (y_train == c)) if thr else space
                sc = with_about(prep, sc, X_full, train, y_train == c) if prep.cfg.iba.about else sc
                cbase[c] = sc.with_copula(prep.cfg.iba.tnorm, train)
            jobs = int(os.environ.get("IBALAB_CLASS_JOBS", "1"))
            busy = prep.cfg.iba.search != "none" or prep.cfg.iba.selection == "sparse"
            if jobs > 1 and busy:  # one process per class formula search
                from joblib import Parallel, delayed

                found = Parallel(n_jobs=jobs)(
                    delayed(select_statements)(
                        prep, cbase[c], train, (y_train == c).astype(float), "binary", blocks_train
                    )
                    for c in classes
                )
            else:
                found = [
                    select_statements(prep, cbase[c], train, (y_train == c).astype(float), "binary", blocks_train)
                    for c in classes
                ]
            cspace = {c: f[0] for c, f in zip(classes, found)}
            for c, (_sp, sol, _info) in zip(classes, found):
                Zs.append(cspace[c].features(sol, prep.cfg.iba.tnorm))
                formulas[str(c)] = cspace[c].describe(sol)
                sols[str(c)] = sol
                spaces[str(c)] = cspace[c]
            names = [
                f"{c}: {spaces[c].groups[g]}" for c, sol in sols.items() for g, x in enumerate(sol) if x is not None
            ]
            # names starting with "_" hold objects for the app; they are not written to result files
            return np.hstack(Zs), {
                "formula_per_class": formulas,
                "n_literals": int(sum(n_literals(s) for s in sols.values())),
                "feature_names": names,
                "transforms": tchoice,
                "_space": space,
                "_spaces": spaces,
                "_solutions": sols,
            }
        if prep.cfg.iba.thresholds != "off":
            space = with_thresholds(prep, space, X_full, train, y_train)
        if prep.cfg.iba.about_levels:
            space = with_about_levels(prep, space, X_full, train, y_train)
        if prep.cfg.iba.about and task in ("binary", "anomaly"):  # "x about v": v typical of the event class
            space = with_about(prep, space, X_full, train, y_train == 1)
        space = space.with_copula(prep.cfg.iba.tnorm, train)
        space, sol, info = select_statements(prep, space, train, y_train, task, blocks_train)
        Z = space.features(sol, prep.cfg.iba.tnorm)
        active = [space.groups[g] for g, s in enumerate(sol) if s is not None]
        return Z, {
            "formula": space.describe(sol),
            "formula_dict": space.to_dict(sol),
            "feature_names": active,
            "n_literals": n_literals(sol),
            "groups": groups,
            "transforms": tchoice,
            "search": {k: v for k, v in info.items() if not k.startswith("_")},
            "_history": info.get("_history", []),
            "_space": space,
            "_solution": sol,
        }
    # benchmarks see the same variables as the formulas: the selected groups' columns and embeddings
    g_cfg = prep.cfg.groups
    emb = [
        (name, E)
        for name, E in prep.frame.embeddings.items()
        if prep.cfg.embeddings.mode != "exclude"
        and f"emb:{name}" not in g_cfg.exclude
        and (not g_cfg.include or f"emb:{name}" in g_cfg.include)
    ]
    in_groups = {c for cols in groups.values() for c in cols}
    keep = [i for i, c in enumerate(cols) if prep.origin[c] in in_groups]
    X_full = X_full[:, keep]
    cols = [cols[i] for i in keep]
    mu, sd = X_full[train].mean(0), X_full[train].std(0)
    Xs = (X_full - mu) / np.where(sd > 0, sd, 1.0)  # a column constant in training stays a plain offset
    # input names, kept in memory only (keys starting with "_" are not written): interpretability measures
    names = cols + [f"emb:{name}[{k}]" for name, E in emb for k in range(E.shape[1])]
    if rep == "raw":
        parts = [Xs] + [(E - E[train].mean(0)) / (E[train].std(0) + 1e-9) for _, E in emb]
        return np.hstack(parts), {"n_features": int(sum(p.shape[1] for p in parts)), "_input_names": names}
    if rep == "raw_about":
        # control for the "about" predicates: every raw variable plus, for every class and raw variable, the
        # log of the same Gaussian membership the formulas use (-0.5 z^2 around the class's training median).
        # Same inputs as per-class IBA with about + log link, but no formulas and no search.
        if task != "multiclass":
            raise ValueError("iba.representation 'raw_about' needs a multiclass task")
        parts = [Xs]
        raw_idx = [i for i, c in enumerate(cols) if transform_of(c) == "raw"]
        for c in np.unique(y_train):
            in_c = train[y_train == c]
            for i in raw_idx:
                xc = X_full[in_c, i]
                mu = float(np.median(xc))
                q75, q25 = np.percentile(xc, [75, 25])
                sc = max((q75 - q25) / 1.349, 0.5 * float(np.std(xc)), 1e-6 * (abs(mu) + 1.0))
                m = np.clip(np.exp(-0.5 * ((X_full[:, i] - mu) / sc) ** 2), 0.01, 0.99)
                parts.append(np.log(m)[:, None])
        parts += [(E - E[train].mean(0)) / (E[train].std(0) + 1e-9) for _, E in emb]
        return np.hstack(parts), {"n_features": int(sum(p.shape[1] for p in parts))}
    from sklearn.decomposition import PCA

    if rep == "pca":
        parts = [Xs] + [(E - E[train].mean(0)) / (E[train].std(0) + 1e-9) for _, E in emb]
        A = np.hstack(parts)
        k = min(len(groups) + len(emb), A.shape[1])
        p = PCA(k, random_state=0).fit(A[train])
        return p.transform(A), {"components": k, "explained": float(p.explained_variance_ratio_.sum())}
    if rep == "group_pca":
        out = []
        for base_cols in groups.values():
            idx = [i for i, c in enumerate(cols) if prep.origin[c] in base_cols]
            if idx:
                out.append(PCA(1).fit(Xs[np.ix_(train, idx)]).transform(Xs[:, idx]))
        for _, E in emb:
            Es = (E - E[train].mean(0)) / (E[train].std(0) + 1e-9)
            out.append(PCA(1).fit(Es[train]).transform(Es))
        return np.hstack(out), {"components": len(out)}
    if rep == "lasso":
        from sklearn.linear_model import LassoCV

        from .estimators import logistic_regression

        A = np.hstack([Xs] + [(E - E[train].mean(0)) / (E[train].std(0) + 1e-9) for _, E in emb])
        if task == "regression":
            coef = LassoCV(cv=3, random_state=0).fit(A[train], y_train).coef_
        elif len(np.unique(y_train)) < 2:  # no events in this training window: nothing to select on
            return A[:, :0], {"selected": 0}
        else:
            C = float(prep.cfg.estimator.params.get("lasso_C", 0.05))  # tunable; 0.05 unless set
            m = logistic_regression(C=C, l1_ratio=1.0, solver="saga", max_iter=500).fit(A[train], y_train)
            coef = np.abs(m.coef_).sum(axis=0)
        keep = np.flatnonzero(np.abs(coef) > 1e-8)
        if len(keep) == 0:
            keep = np.array([int(np.argmax(np.abs(coef)))])
        return A[:, keep], {"selected": int(len(keep)), "_input_names": [names[i] for i in keep]}
    raise ValueError(rep)


def run_split(prep: Prepared, train: np.ndarray, test: np.ndarray, X_full: np.ndarray | None = None) -> SplitResult:
    t0 = time.time()
    task = prep.task
    y_all = _binary_labels(prep, train) if task in ("binary", "anomaly") else prep.y_raw
    y_train = y_all[train]
    X_full = _impute(prep.X, train) if X_full is None else X_full
    groups = resolve_groups(prep, train)
    blocks_train = None if prep.frame.blocks is None else prep.frame.blocks[train]
    Z, info = represent(prep, groups, X_full, train, y_train, task, blocks_train)
    if prep.cfg.iba.representation == "iba" and prep.cfg.iba.link == "log":
        Z = np.log(np.clip(Z, prep.cfg.iba.link_floor, 1.0))
    name, params = prep.cfg.estimator.name, prep.cfg.estimator.params
    if prep.cfg.iba.weights == "manual":  # statements and weights frozen: only the attributes' scaling was fitted
        names = list(info.get("feature_names", []))
        given = prep.cfg.iba.manual_weights
        weights = [float(given.get(n, 0.0)) for n in names]
        name, params = "frozen", {"weights": weights, "intercept": prep.cfg.iba.manual_intercept}
        info["unweighted"] = [n for n in names if n not in given]  # statements the source had no weight for
        info["unused_weights"] = [n for n in given if n not in names]  # source statements the target lost
    est = Estimator(name, task, params, prep.cfg.iba.seed, prep.cfg.estimator.family).fit(Z[train], y_train)
    pred = est.predict(Z[test])
    if prep.cfg.estimator.calibration == "temperature" and name != "frozen" and not est.constant_:
        temp = fit_temperature(prep, est, Z, train, y_train, task, blocks_train)
        pred = apply_temperature(pred, temp, task)
        info["temperature"] = round(temp, 4)
    info["seconds"] = round(time.time() - t0, 2)
    info["_train"] = train
    if est.name == "linear" and not est.constant_ and task != "multiclass" and "feature_names" in info:
        info["coefficients"] = dict(
            zip(info.get("feature_names", []), np.atleast_2d(est._final().coef_)[0].round(4).tolist())
        )
        raw = est.raw_linear()
        if raw is not None:  # the same model on the statements' values: what a frozen model (iba.weights: manual) takes
            info["linear_model"] = {"weights": dict(zip(info["feature_names"], raw[0].tolist())), "intercept": raw[1]}
    if est.name == "frozen":
        info["coefficients"] = dict(zip(info.get("feature_names", []), [round(w, 4) for w in est.w_.tolist()]))
    info["classes"] = list(est.classes_) if task == "multiclass" else None
    res = SplitResult(test, pred, y_all[test], info)
    res.model = (est, Z)  # kept in memory for explanations (not serialised)
    return res


# ----------------------------------------------------------------------------- a study
def apply_temperature(pred: np.ndarray, temp: float, task: str) -> np.ndarray:
    """Probabilities with their log-odds divided by ``temp`` (> 1 softens, < 1 sharpens)."""
    eps = 1e-12
    if task == "multiclass":
        logp = np.log(np.clip(pred, eps, 1.0)) / temp
        logp -= logp.max(axis=1, keepdims=True)
        e = np.exp(logp)
        return e / e.sum(axis=1, keepdims=True)
    p = np.clip(np.asarray(pred, dtype=np.float64), eps, 1 - eps)
    return 1.0 / (1.0 + np.exp(-np.log(p / (1 - p)) / temp))


def fit_temperature(prep: Prepared, est: Estimator, Z, train, y_train, task: str, blocks_train) -> float:
    """One temperature for the model's probabilities, fitted on out-of-fold predictions inside the training rows:
    the model on top is refitted on each inner fold (blocks kept whole, time order kept) and the temperature that
    minimises the log loss of the held-out parts is chosen (searched on log scale between 1/20 and 20)."""
    from scipy.optimize import minimize_scalar

    folds = _inner(prep, train, y_train, task, blocks_train)
    ps, ys = [], []
    for tr, va in folds:
        if task != "multiclass" and len(np.unique(y_train[tr])) < 2:
            continue
        e = Estimator(est.name, task, est.params, est.seed).fit(Z[train[tr]], y_train[tr])
        p = e.predict(Z[train[va]])
        if task == "multiclass":
            full = np.full((len(va), len(est.classes_)), 1e-12)
            idx = {c: i for i, c in enumerate(est.classes_)}
            for j, c in enumerate(e.classes_):
                full[:, idx[c]] = p[:, j]
            p = full / full.sum(axis=1, keepdims=True)
        ps.append(p)
        ys.append(y_train[va])
    if not ps:
        return 1.0
    P, Y = np.concatenate(ps), np.concatenate(ys)
    classes = list(est.classes_) if task == "multiclass" else None

    def loss(log_t: float) -> float:
        q = apply_temperature(P, float(np.exp(log_t)), task)
        return float(np.mean(pointwise_loss(task, Y, q, *([classes] if classes else []))))

    r = minimize_scalar(loss, bounds=(-3.0, 3.0), method="bounded", options={"xatol": 1e-3})
    return float(np.exp(r.x)) if loss(r.x) < loss(0.0) else 1.0


@dataclass
class StudyResult:
    cfg: StudyConfig
    splits: list[SplitResult]
    metrics: dict[str, float]
    split_metrics: list[dict[str, float]]
    predictions: pd.DataFrame
    seconds: float

    @property
    def primary(self) -> float:
        return self.metrics[PRIMARY[self.cfg.task.kind]]


def study_splits(prep: Prepared) -> list[tuple[str, np.ndarray, np.ndarray]]:
    cfg, fr = prep.cfg, prep.frame
    ev = cfg.evaluation
    y_strat = (
        prep.y_raw if prep.task in ("multiclass", "binary", "anomaly") and cfg.task.threshold_quantile is None else None
    )
    if fr.fixed_test:
        conf = np.zeros(len(fr), bool)
        for m in fr.fixed_test.values():
            conf |= m
    else:
        conf = holdout_mask(len(fr), fr.time_series, fr.blocks, y_strat, ev.test_fraction, ev.seed)
    eligible = np.zeros(len(fr), bool)
    eligible[prep.rows] = True
    dev_rows = np.flatnonzero(eligible & ~conf)
    if ev.stage == "rolling":
        return rolling_windows(prep, eligible, conf, dev_rows, y_strat)
    if ev.stage == "confirmation":
        if fr.fixed_test:
            return [(name, dev_rows, np.flatnonzero(eligible & m)) for name, m in fr.fixed_test.items()]
        tr = dev_rows
        if fr.time_series and fr.blocks is None:
            first = np.flatnonzero(conf & eligible)[0]
            tr = dev_rows[dev_rows < first - prep.purge]
        return [("confirmation", tr, np.flatnonzero(eligible & conf))]
    out = splits(
        dev_rows,
        time_series=fr.time_series,
        blocks=fr.blocks,
        y=y_strat,
        n_splits=ev.n_splits,
        purge=prep.purge,
        repeats=ev.repeats,
        seed=ev.seed,
    )
    return [(f"split{i}", tr, te) for i, (tr, te) in enumerate(out)]


def rolling_windows(prep: Prepared, eligible, conf, dev_rows, y_strat) -> list[tuple[str, np.ndarray, np.ndarray]]:
    """The hold-out cut into several test windows, so a comparison has a spread instead of one number.

    Time series: consecutive windows, each trained on everything before it (development rows and earlier windows,
    minus the purge gap). Blocks (experiments, days, people): groups of hold-out blocks. Fixed test sets: each cut
    into consecutive parts. Other tables: stratified parts of the hold-out. The last three train on development rows.
    """
    fr, k = prep.frame, max(1, prep.cfg.evaluation.windows)
    hold = eligible & conf
    if fr.blocks is not None:
        blocks = pd.unique(fr.blocks[hold])
        parts = np.array_split(np.asarray(blocks), min(k, len(blocks)))
        return [(f"window{i + 1}", dev_rows, np.flatnonzero(hold & np.isin(fr.blocks, p))) for i, p in enumerate(parts)]
    if fr.fixed_test:
        out = []
        for name, m in fr.fixed_test.items():
            for i, part in enumerate(np.array_split(np.flatnonzero(eligible & m), k)):
                out.append((f"{name}, part {i + 1}", dev_rows, part))
        return out
    rows = np.flatnonzero(hold)
    if fr.time_series:
        idx = np.arange(len(fr))
        return [
            (f"window{i + 1}", np.flatnonzero(eligible & (idx < part[0] - prep.purge)), part)
            for i, part in enumerate(np.array_split(rows, k))
        ]
    from sklearn.model_selection import KFold, StratifiedKFold

    if y_strat is not None:
        cut = StratifiedKFold(k, shuffle=True, random_state=0).split(rows, y_strat[rows])
    else:
        cut = KFold(k, shuffle=True, random_state=0).split(rows)
    return [(f"window{i + 1}", dev_rows, rows[te]) for i, (_, te) in enumerate(cut)]


def run_multilabel(cfg: StudyConfig, frame: Frame | None = None, progress=None) -> StudyResult:
    """Binary relevance: one formula set and one sigmoid per label, all labels on the same splits.

    Splits are stratified on the number of labels a row carries, so every label sees the same training and test
    rows; each label is then an ordinary binary study (formulas, search, model on top) on those rows.
    """
    t0 = time.time()
    frame = frame if frame is not None else load(cfg.data.source, **cfg.data.params)
    labels = list(cfg.task.labels or frame.meta.get("labels") or [])
    if not labels:
        raise KeyError("a multilabel task needs task.labels or a source that lists its labels")
    shared = cfg.iba.shared_labels and cfg.iba.representation == "iba"
    per_label = {"task.kind": "binary", "task.labels": None, "iba.shared_labels": False}
    cfgs = [override(cfg, **{**per_label, "task.target": lab}) for lab in labels]
    base = prepare(cfgs[0], frame)
    Y = np.column_stack([frame.df[lab].to_numpy(float) for lab in labels])
    card = np.minimum(Y.sum(1), 4).astype(int).astype(str)  # labels per row, capped, for stratification
    strat = Prepared(cfgs[0], base.frame, "multiclass", card, base.X, base.origin, base.rows, None, base.purge)
    plan = study_splits(strat)
    preps = [
        Prepared(c, base.frame, "binary", Y[:, j], base.X, base.origin, base.rows, None, base.purge)
        for j, c in enumerate(cfgs)
    ]
    X_full = None
    results, rows, split_metrics = [], [], []
    for i, (name, tr, te) in enumerate(plan):
        if progress:
            progress(i, len(plan), name)
        if shared:
            per, shared_info = _shared_split(preps, tr, te, Y)
            P = np.column_stack([r.pred for r in per])
            info = {
                "split": name,
                "seconds": shared_info.pop("seconds"),
                **shared_info,
                "_per_label": per,
            }
            r = SplitResult(te, P, Y[te], info)
            results.append(r)
            split_metrics.append({"split": name, "n_test": len(te), **multilabel_metrics(Y[te], P)})
            Pc = np.clip(P, 1e-12, 1 - 1e-12)
            loss = -(Y[te] * np.log(Pc) + (1 - Y[te]) * np.log(1 - Pc)).mean(1)
            rows.append(pd.DataFrame({"row": te, "split": name, "loss": loss}))
            continue
        per = []
        for p in preps:
            X_full = _impute(base.X, tr) if X_full is None else X_full
            per.append(run_split(p, tr, te, X_full))
        X_full = None
        P = np.column_stack([r.pred for r in per])
        info = {
            "split": name,
            "seconds": round(sum(r.info["seconds"] for r in per), 2),
            "n_literals": int(sum(r.info.get("n_literals", 0) or 0 for r in per)),
            "formula_per_label": {lab: r.info.get("formula") for lab, r in zip(labels, per) if r.info.get("formula")},
            "_per_label": per,
        }
        r = SplitResult(te, P, Y[te], info)
        results.append(r)
        split_metrics.append({"split": name, "n_test": len(te), **multilabel_metrics(Y[te], P)})
        Pc = np.clip(P, 1e-12, 1 - 1e-12)
        loss = -(Y[te] * np.log(Pc) + (1 - Y[te]) * np.log(1 - Pc)).mean(1)
        rows.append(pd.DataFrame({"row": te, "split": name, "loss": loss}))
    pred = pd.concat(rows, ignore_index=True)
    P_all = np.vstack([r.pred for r in results])
    Y_all = np.vstack([r.y for r in results])
    return StudyResult(cfg, results, multilabel_metrics(Y_all, P_all), split_metrics, pred, round(time.time() - t0, 1))


def _shared_split(preps: list[Prepared], tr: np.ndarray, te: np.ndarray, Y: np.ndarray):
    """Multilabel with one formula set for all labels: the statements are chosen once, on every label together
    (mean association for the start, mean inner-fold log loss for the search), and each label gets its own
    weights on them."""
    t0 = time.time()
    p0 = preps[0]
    X_full = _impute(p0.X, tr)
    groups = resolve_groups(p0, tr)
    blocks_train = None if p0.frame.blocks is None else p0.frame.blocks[tr]
    space = (
        build_space(p0, groups, X_full, tr, Y[tr, 0], "binary")
        .with_copula(p0.cfg.iba.tnorm, tr)
        .with_statements(p0.cfg.iba.statements)
    )
    sol, sinfo = choose_formula(p0, space, tr, Y[tr], "binary", blocks_train)
    Z = space.features(sol, p0.cfg.iba.tnorm)
    if p0.cfg.iba.link == "log":
        Z = np.log(np.clip(Z, p0.cfg.iba.link_floor, 1.0))
    active = [space.groups[g] for g, x in enumerate(sol) if x is not None]
    per = []
    for j, p in enumerate(preps):
        est = Estimator(p.cfg.estimator.name, "binary", p.cfg.estimator.params, p.cfg.iba.seed).fit(Z[tr], Y[tr, j])
        pred = est.predict(Z[te])
        info = {
            "feature_names": active,
            "_train": tr,
            "formula": space.describe(sol),
            "_space": space,
            "_solution": sol,
        }
        if est.name == "linear" and not est.constant_:
            info["coefficients"] = dict(zip(active, np.atleast_2d(est._final().coef_)[0].round(4).tolist()))
        r = SplitResult(te, pred, Y[te, j], info)
        r.model = (est, Z)
        per.append(r)
    out = {
        "seconds": round(time.time() - t0, 2),
        "n_literals": int(n_literals(sol)),
        "formula": space.describe(sol),
        "formula_dict": space.to_dict(sol),
        "weights_per_label": {q.cfg.task.target: r.info.get("coefficients") for q, r in zip(preps, per)},
        "search": {k: v for k, v in sinfo.items() if not k.startswith("_")},
    }
    return per, out


def run_study(cfg: StudyConfig, frame: Frame | None = None, prep: Prepared | None = None, progress=None) -> StudyResult:
    if cfg.task.kind == "multilabel":
        return run_multilabel(cfg, frame, progress)
    t0 = time.time()
    prep = prep or prepare(cfg, frame)
    if prep.cfg is not cfg:
        prep = Prepared(
            cfg, prep.frame, cfg.task.kind, prep.y_raw, prep.X, prep.origin, prep.rows, prep.naive, prep.purge
        )
    results, rows = [], []
    plan = study_splits(prep)
    for i, (name, tr, te) in enumerate(plan):
        if progress:
            progress(i, len(plan), name)
        r = run_split(prep, tr, te)
        r.info["split"] = name
        results.append(r)
    task = cfg.task.kind
    split_metrics = []
    for r in results:
        naive = None if prep.naive is None else prep.naive[r.test]
        split_metrics.append(
            {
                "split": r.info["split"],
                "n_test": len(r.test),
                **metrics(task, r.y, r.pred, r.info.get("classes"), naive),
                **extra_metrics(cfg.evaluation.extra_metrics, r.y, r.pred),
            }
        )
        df = pd.DataFrame({"row": r.test, "split": r.info["split"], "y": r.y})
        if task == "multiclass":
            df["loss"] = pointwise_loss(task, r.y, r.pred, r.info["classes"])
            df["pred"] = np.asarray(r.info["classes"])[np.argmax(r.pred, axis=1)]
        else:
            df["pred"] = r.pred
            df["loss"] = pointwise_loss(task, r.y, r.pred)
        if prep.naive is not None:
            df["naive"] = prep.naive[r.test]
        rows.append(df)
    pred = pd.concat(rows, ignore_index=True)
    if task == "multiclass":
        classes = results[0].info["classes"]
        P = np.vstack([r.pred if r.info["classes"] == classes else _align(r, classes) for r in results])
        overall = metrics(task, pred["y"].to_numpy(), P, classes)
    else:
        overall = metrics(
            task,
            pred["y"].to_numpy(),
            pred["pred"].to_numpy(),
            None,
            pred["naive"].to_numpy() if "naive" in pred else None,
        )
        overall |= extra_metrics(cfg.evaluation.extra_metrics, pred["y"].to_numpy(), pred["pred"].to_numpy())
    return StudyResult(cfg, results, overall, split_metrics, pred, round(time.time() - t0, 1))


def _align(r: SplitResult, classes) -> np.ndarray:
    out = np.zeros((len(r.pred), len(classes)))
    for j, c in enumerate(r.info["classes"]):
        out[:, classes.index(c)] = r.pred[:, j]
    return out
