"""Sparse statement selection: many candidate statements, a few chosen by a sparse fit.

The formula search keeps one conjunction per group (or ``iba.statements`` of them) and moves literals around.
Here the statements are chosen the way RuleFit chooses rules, but every candidate is an IBA statement:

1. **Candidates.** Per group: every single literal (an attribute, and with the log link also its negation), all
   pairs of the group's strongest attributes in every polarity, and longer conjunctions grown by a beam up to the
   group's literal limit. With ``iba.cross_groups = k``, also pairs of literals from two different groups (each
   group's k strongest literals), the only statements that can express an interaction between groups.
2. **Order.** A lasso path on the candidates' values (after the link), standardised: as the penalty falls,
   statements enter one by one.
3. **Choice.** Each point of the path is scored on the inner folds of the training rows: the path is recomputed on
   each fold's training part, the statements it holds are refitted without a penalty (the search's own quick
   loss), and the loss is taken on the held-out part, times ``1 + literal_penalty * literals`` as in the search.
   The point with the lowest score among those with at most ``iba.max_statements`` statements wins (0 = no cap);
   its statements are refitted by the model on top (``estimator``) on all training rows.

The result is an ordinary IBA model: a weighted sum of conjunctions of graded attributes.
"""

from __future__ import annotations

import numpy as np

from .estimators import quick_loss
from .formula import PredicateSpace, limit

TOP = 8  # strongest attributes per group that build pairs and longer conjunctions
BEAM = 16  # conjunctions of one length extended to the next
PER_GROUP = 40  # candidates kept per group (singles always kept)
CROSS_KEEP = 60  # cross-group candidates kept
CHUNK_CELLS = 20_000_000  # cross-group pairs are scored in blocks of at most this many cells (rows x pairs)
N_ALPHAS = 30


def _link(Z: np.ndarray, link: str, floor: float) -> np.ndarray:
    return np.log(np.clip(Z, floor, 1.0)) if link == "log" else Z


def _corr(F: np.ndarray, y: np.ndarray) -> np.ndarray:
    """|Pearson correlation| of every column of F with y (0 for a constant column)."""
    Fc = F - F.mean(0)
    yc = y - y.mean()
    den = np.sqrt((Fc**2).sum(0) * (yc**2).sum())
    with np.errstate(invalid="ignore", divide="ignore"):
        r = np.abs(Fc.T @ yc) / den
    return np.nan_to_num(r)


def _conj(P: np.ndarray, members: list[int], lits, tnorm: str, gp=None) -> np.ndarray:
    from .algebra import conjunction

    a = [members[j] for j, pos in lits if pos]
    n = [members[j] for j, pos in lits if not pos]
    return conjunction(P, a, n, tnorm, gp)


def candidates(
    space: PredicateSpace, train: np.ndarray, y: np.ndarray, max_lit, tnorm: str, link: str, floor: float, cross: int
) -> list[tuple[list[int], frozenset, str]]:
    """Candidate statements as (members, literals over those members, group name)."""
    P_tr = space.P[train]
    out: list[tuple[list[int], frozenset, str]] = []
    strongest: list[list[tuple[float, int, int, bool]]] = []  # per group: (score, group, local j, asserted)
    for g, idx in enumerate(space.members):
        if not idx:
            strongest.append([])
            continue
        lits = [(j, True) for j in range(len(idx))]
        if link == "log":
            lits += [(j, False) for j in range(len(idx))]
        Zs = np.column_stack([_conj(P_tr, idx, [lit], tnorm, space.gp) for lit in lits])
        s = _corr(_link(Zs, link, floor), y)
        if link != "log":  # NOT x = 1 - x: as strong as x under a linear model; its sign tells the polarity
            yc = y - y.mean()
            sign = np.sign((Zs - Zs.mean(0)).T @ yc)
            score_lit = {(j, sign[j] >= 0): s[j] for j in range(len(idx))}
        else:
            score_lit = {lit: s[i] for i, lit in enumerate(lits)}
        strongest.append(sorted(((v, g, j, pos) for (j, pos), v in score_lit.items()), reverse=True))
        group = [(frozenset([lit]), float(v)) for lit, v in zip(lits, s)]
        best_attr = {}
        for (j, _pos), v in score_lit.items():
            best_attr[j] = max(best_attr.get(j, 0.0), v)
        top = sorted(best_attr, key=lambda j: -best_attr[j])[:TOP]
        L = min(limit(max_lit, g), len(idx))
        seen = {c for c, _ in group}
        level = [frozenset([(j, p)]) for j in top for p in (True, False)]
        for _size in range(2, L + 1):
            new = set()
            for base in level:
                used = {j for j, _ in base}
                for j in top:
                    if j in used:
                        continue
                    for p in (True, False):
                        c = base | {(j, p)}
                        if c not in seen:
                            new.add(c)
            if not new:
                break
            new = list(new)
            Zn = np.column_stack([_conj(P_tr, idx, c, tnorm, space.gp) for c in new])
            sn = _corr(_link(Zn, link, floor), y)
            order = np.argsort(-sn)
            group += [(new[i], float(sn[i])) for i in order]
            seen.update(new)
            level = [new[i] for i in order[:BEAM]]
        singles = [c for c, _ in group if len(c) == 1]
        rest = sorted((x for x in group if len(x[0]) > 1), key=lambda x: -x[1])[: max(0, PER_GROUP - len(singles))]
        out += [(idx, c, space.groups[g]) for c in singles] + [(idx, c, space.groups[g]) for c, _ in rest]
    if cross > 0:
        heads = [s[:cross] for s in strongest]
        pairs = []
        for g1 in range(len(heads)):
            for g2 in range(g1 + 1, len(heads)):
                for _v1, _, j1, p1 in heads[g1]:
                    for _v2, _, j2, p2 in heads[g2]:
                        m1, m2 = space.members[g1], space.members[g2]
                        pairs.append((m1 + m2, frozenset([(j1, p1), (len(m1) + j2, p2)]), g1, g2))
        if pairs:
            # With many groups (hundreds of inputs) the pairs number tens of thousands: score them a block at a time
            # so their columns are never all in memory. Blocks are used only when one would be too large, and each
            # column's score is the same either way.
            step = max(1, CHUNK_CELLS // max(len(P_tr), 1))
            sc = np.concatenate(
                [
                    _corr(
                        _link(
                            np.column_stack([_conj(P_tr, m, c, tnorm, space.gp) for m, c, _, _ in pairs[a : a + step]]),
                            link,
                            floor,
                        ),
                        y,
                    )
                    for a in range(0, len(pairs), step)
                ]
            )
            for i in np.argsort(-sc)[:CROSS_KEEP]:
                m, c, g1, g2 = pairs[i]
                out.append((m, c, f"{space.groups[g1]} & {space.groups[g2]}"))
    return out


def _standardise(F: np.ndarray, rows: np.ndarray) -> np.ndarray:
    mu, sd = F[rows].mean(0), F[rows].std(0)
    return (F - mu) / np.where(sd > 1e-12, sd, 1.0)


def _path(F: np.ndarray, y: np.ndarray, alphas: np.ndarray) -> np.ndarray:
    """Lasso coefficients (candidates x alphas) on standardised columns and a centred target."""
    import warnings

    from sklearn.exceptions import ConvergenceWarning
    from sklearn.linear_model import lasso_path

    with warnings.catch_warnings():  # the order in which statements enter matters here, not the last digits
        warnings.simplefilter("ignore", ConvergenceWarning)
        _, coefs, _ = lasso_path(F, y - y.mean(), alphas=alphas, max_iter=3000, tol=1e-3)
    return coefs


def select(
    space: PredicateSpace,
    train: np.ndarray,
    y_train: np.ndarray,
    task: str,
    folds,
    *,
    max_lit,
    tnorm: str,
    link: str,
    floor: float,
    cross: int,
    max_statements: int,
    literal_penalty: float,
    choice: str = "1se",
) -> tuple[PredicateSpace, tuple, dict]:
    """The chosen statements as a predicate space (one slot per statement) and its solution."""
    y = np.asarray(y_train, dtype=np.float64)
    cands = candidates(space, train, y, max_lit, tnorm, link, floor, cross)
    if not cands:
        return PredicateSpace(space.P, space.names, [], [], None, space.gp), (), {"candidates": 0, "selected": 0}
    Z = np.column_stack([_conj(space.P, m, c, tnorm, space.gp) for m, c, _ in cands])
    F = _link(Z, link, floor)
    keep = np.flatnonzero(F[train].std(0) > 1e-12)  # a statement constant on the training rows carries nothing
    cands, F = [cands[i] for i in keep], F[:, keep]
    F_tr = F[train]
    sizes = np.array([len(c) for _, c, _ in cands])
    Fs = _standardise(F_tr, np.arange(len(train)))
    a_max = np.abs(Fs.T @ (y - y.mean())).max() / len(y)
    alphas = a_max * np.logspace(0, -3, N_ALPHAS)
    loss = quick_loss(task)
    scores = np.zeros((len(folds), N_ALPHAS))
    for f, (tr, va) in enumerate(folds):
        Ff = _standardise(F_tr, tr)
        coefs = _path(Ff[tr], y[tr], alphas)
        seen: dict = {}
        for a in range(N_ALPHAS):
            sup = np.flatnonzero(np.abs(coefs[:, a]) > 1e-10)
            if max_statements and len(sup) > max_statements:
                sup = sup[np.argsort(-np.abs(coefs[sup, a]))[:max_statements]]
            k = tuple(sorted(sup))
            if k not in seen:
                lv = loss(F_tr[np.ix_(tr, sup)], y[tr], F_tr[np.ix_(va, sup)], y[va])
                seen[k] = lv * (1 + literal_penalty * sizes[sup].sum())
            scores[f, a] = seen[k]
    full = _path(Fs, y, alphas)
    supports = []
    for a in range(N_ALPHAS):
        sup = np.flatnonzero(np.abs(full[:, a]) > 1e-10)
        if max_statements and len(sup) > max_statements:
            sup = sup[np.argsort(-np.abs(full[sup, a]))[:max_statements]]
        supports.append(sup)
    mean = scores.mean(0)
    best = int(np.argmin(mean))
    if choice == "1se":  # the sparsest point whose score is within one standard error of the best
        se = scores[:, best].std(ddof=1) / np.sqrt(len(folds)) if len(folds) > 1 else 0.0
        best = next(a for a in range(N_ALPHAS) if mean[a] <= mean[best] + se)
    elif choice == "cap":  # as many statements as allowed: the last point of the path within the cap
        best = max(a for a in range(N_ALPHAS) if not max_statements or len(supports[a]) <= max_statements)
    sup = supports[best]
    groups, members, sol, count = [], [], [], {}
    for i in sorted(sup, key=lambda i: (cands[i][2], sizes[i])):
        m, c, name = cands[i]
        count[name] = count.get(name, 0) + 1
        groups.append(name if count[name] == 1 else f"{name} ({count[name]})")
        members.append(list(m))
        sol.append(c)
    out = PredicateSpace(space.P, space.names, groups, members, None, space.gp)
    info = {
        "candidates": len(cands),
        "cross_candidates": sum(" & " in n for _, _, n in cands),
        "selected": len(sup),
        "path_point": best,
        "path_scores": [round(float(v), 6) for v in mean],
    }
    return out, tuple(sol), info


def _quick_predict(Ztr: np.ndarray, ytr: np.ndarray, task: str) -> np.ndarray:
    """In-sample predictions of the search's quick model (ridge, or logistic regression at C = 1)."""
    if Ztr.shape[1] == 0:
        return np.full(len(ytr), ytr.mean())
    mu, sd = Ztr.mean(0), Ztr.std(0) + 1e-9
    A = (Ztr - mu) / sd
    if task == "regression":
        A1 = np.column_stack([np.ones(len(A)), A])
        lam = np.eye(A1.shape[1])
        lam[0, 0] = 0
        return A1 @ np.linalg.solve(A1.T @ A1 + lam, A1.T @ ytr)
    from .estimators import logistic_regression

    if len(np.unique(ytr)) < 2:
        return np.full(len(ytr), ytr.mean())
    return logistic_regression(C=1.0, max_iter=200).fit(A, ytr).predict_proba(A)[:, 1]


def statement_pairs(space: PredicateSpace, sol: tuple, tnorm: str, fold_P: list | None = None):
    """E32: each chosen statement becomes an attribute "[its text]" (its truth value, a new column of P), and every
    two statements of different slots give the candidates "A AND B" (all their literals) and "A AND NOT B" (A's
    literals and NOT [B]). Returns the widened space, the candidates, the literal count of each new column (the
    literals of its statement, for the literal penalty) and the per-fold matrices widened the same way."""
    from .formula import _literal_text

    slots = [g for g, s_ in enumerate(sol) if s_ is not None]
    if len(slots) < 2 or space.gp is not None:
        return space, [], {}, fold_P
    k0 = space.P.shape[1]
    Phi = space.features(tuple(sol[g] if g in slots else None for g in range(len(sol))), tnorm)
    names, weights = list(space.names), {}
    for i, g in enumerate(slots):
        text = " AND ".join(_literal_text(space.names[space.members[g][j]], pos) for j, pos in sorted(sol[g]))
        names.append(f"[{text}]")
        weights[k0 + i] = len(sol[g])
    P = np.hstack([space.P, Phi])
    if fold_P is not None:
        fold_P = [
            np.hstack(
                [
                    Pf,
                    PredicateSpace(Pf, space.names, space.groups, space.members, space.extra, space.gp).features(
                        sol, tnorm
                    ),
                ]
            )
            for Pf in fold_P
        ]
    cands = []
    for a in slots:
        for i, b in enumerate(slots):
            if a == b or space.groups[a] == space.groups[b]:
                continue
            ma, mb = list(space.members[a]), list(space.members[b])
            la = set(sol[a])
            if a < b:  # A AND B: every literal of both
                cands.append(
                    (
                        ma + mb,
                        frozenset(la | {(len(ma) + j, pos) for j, pos in sol[b]}),
                        f"{space.groups[a]} & {space.groups[b]}",
                    )
                )
            cands.append(
                (ma + [k0 + i], frozenset(la | {(len(ma), False)}), f"{space.groups[a]} & NOT {space.groups[b]}")
            )
    out = PredicateSpace(P, names, space.groups, space.members, space.extra, space.gp, space.refit)
    return out, cands, weights, fold_P


def grow(
    space: PredicateSpace,
    sol: tuple,
    train: np.ndarray,
    y_train: np.ndarray,
    task: str,
    folds,
    *,
    max_lit,
    tnorm: str,
    link: str,
    floor: float,
    cross: int,
    add: int,
    literal_penalty: float,
    min_gain: float = 0.005,
    shortlist: int = 8,
    groups_space: PredicateSpace | None = None,
    rule: str = "gain",
    fold_slack: int = 0,
    extra_candidates: list | None = None,
    literal_weights: dict | None = None,
    fold_P: list | None = None,
) -> tuple[PredicateSpace, tuple, dict]:
    """Add up to ``add`` statements to a chosen formula, one at a time: the candidates most correlated with what the
    current statements leave unexplained (the residual of the quick model on the training rows) are scored on the
    inner folds with the statements already there, and the best one stays if it lowers the score (inner-fold loss
    times ``1 + literal_penalty * literals``) by at least ``min_gain``. The formula's own statements are kept.
    ``groups_space`` is the space with one slot per group, where the candidates come from (default: ``space``).
    ``rule="folds"`` replaces the ``min_gain`` threshold: a candidate qualifies only if it lowers the loss on every
    inner fold but ``fold_slack`` of them, and the best qualifying one stays if the mean score, literal penalty
    included, goes down."""
    y = np.asarray(y_train, dtype=np.float64)
    cands = candidates(groups_space or space, train, y, max_lit, tnorm, link, floor, cross) + list(
        extra_candidates or []
    )
    have = {(tuple(space.members[g]), s) for g, s in enumerate(sol) if s is not None}
    w = literal_weights or {}

    def n_lit(m, lit_set) -> int:
        return sum(w.get(m[j], 1) for j, _ in lit_set)

    cands = [c for c in cands if (tuple(c[0]), c[1]) not in have]
    info = {"candidates": len(cands), "added": []}
    if not cands or add <= 0:
        return space, sol, info
    F = _link(np.column_stack([_conj(space.P, m, c, tnorm, space.gp) for m, c, _ in cands]), link, floor)
    F_tr = F[train]
    ok = F_tr.std(0) > 1e-12
    Z_tr = _link(space.features(sol, tnorm, rows=train), link, floor)
    lits = sum(len(s) for s in sol if s is not None)
    loss = quick_loss(task)

    if fold_P is not None:  # E33: each fold scores with its own cut points
        Zf = [
            _link(
                PredicateSpace(Pf, space.names, space.groups, space.members, space.extra, space.gp).features(
                    sol, tnorm
                ),
                link,
                floor,
            )
            for Pf in fold_P
        ]
        Ff = [
            _link(np.column_stack([_conj(Pf, m, c, tnorm, space.gp) for m, c, _ in cands]), link, floor)
            for Pf in fold_P
        ]
    acc: list[int] = []

    def fold_losses(Z: np.ndarray, cand: int | None = None) -> np.ndarray:
        if fold_P is None:
            return np.array([loss(Z[tr], y[tr], Z[va], y[va]) for tr, va in folds], dtype=np.float64)
        out = []
        for f, (tr, va) in enumerate(folds):
            cols = acc + ([cand] if cand is not None else [])
            Zk = np.column_stack([Zf[f]] + [Ff[f][:, j] for j in cols]) if cols else Zf[f]
            out.append(loss(Zk[tr], y[tr], Zk[va], y[va]))
        return np.array(out, dtype=np.float64)

    def score(Z: np.ndarray, n_lit: int, cand: int | None = None) -> float:
        return float(fold_losses(Z, cand).mean()) * (1 + literal_penalty * n_lit)

    cur_f = fold_losses(Z_tr)
    current = float(cur_f.mean()) * (1 + literal_penalty * lits)
    if rule != "gain":
        info["rule"] = rule
    groups, members, new_sol = list(space.groups), [list(m) for m in space.members], list(sol)
    extra = list(space.extra) if space.extra else [False] * len(groups)
    used = set()
    for _ in range(add):
        r = y - _quick_predict(Z_tr, y, task)
        c = _corr(F_tr, r)
        c[~ok] = 0
        c[list(used)] = 0
        short = [int(i) for i in np.argsort(-c)[:shortlist] if c[i] > 0]
        best = None
        for i in short:
            if rule == "folds":
                f = fold_losses(np.column_stack([Z_tr, F_tr[:, i]]), i)
                if int((f < cur_f).sum()) < len(cur_f) - fold_slack:
                    continue
                v = float(f.mean()) * (1 + literal_penalty * (lits + n_lit(cands[i][0], cands[i][1])))
                if v < current and (best is None or v < best[0]):
                    best = (v, i, f)
            else:
                v = score(np.column_stack([Z_tr, F_tr[:, i]]), lits + n_lit(cands[i][0], cands[i][1]), i)
                if best is None or v < best[0]:
                    best = (v, i, None)
        if best is None or (rule != "folds" and best[0] > current * (1 - min_gain)):
            break
        current, i, f_best = best
        if f_best is not None:
            cur_f = f_best
        used.add(i)
        acc.append(i)
        m, lit_set, name = cands[i]
        n_same = sum(1 for gname in groups if gname == name or gname.startswith(name + " ("))
        groups.append(name if n_same == 0 else f"{name} ({n_same + 1})")
        members.append(list(m))
        new_sol.append(lit_set)
        extra.append(True)
        Z_tr = np.column_stack([Z_tr, F_tr[:, i]])
        lits += n_lit(m, lit_set)
        info["added"].append(groups[-1])
    info["score"] = round(current, 6)
    return PredicateSpace(space.P, space.names, groups, members, extra, space.gp, space.refit), tuple(new_sol), info
