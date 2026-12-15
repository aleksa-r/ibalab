"""Formulas: one conjunction of literals per group, their values, and how a search starts.

A *solution* holds, for every group, either ``None`` (group off) or a frozenset of literals
``(predicate index within the group, asserted?)``. Its IBA features are the conjunction values
of the active groups.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from .algebra import conjunction
from .features import transform_of

Literal = tuple[int, bool]
GroupSol = frozenset | None
Solution = tuple[GroupSol, ...]


def _literal_text(name: str, asserted: bool) -> str:
    """'x high' / 'x NOT high'; an 'about' predicate reads 'x about 100' / 'x NOT about 100', a threshold
    'x above 3.8' / 'x NOT above 3.8', a categorical level 'smoker is yes' / 'smoker is NOT yes'."""
    if name.startswith("["):  # a whole statement used as an attribute (iba.statement_pairs)
        return name if asserted else f"NOT {name}"
    for word in (" about ", " above "):
        if word in name:
            return name if asserted else name.replace(word, f" NOT{word}", 1)
    if " is " in name and transform_of(name) in ("raw", "lag"):  # a categorical level: "smoker is yes"
        return name if asserted else name.replace(" is ", " is NOT ", 1)
    return f"{name} {'high' if asserted else 'NOT high'}"


@dataclass
class PredicateSpace:
    """Predicate matrix (rows x predicates) organised in groups."""

    P: np.ndarray
    names: list[str]  # predicate column names
    groups: list[str]  # group names
    members: list[list[int]]  # predicate column indices of each group
    extra: list[bool] | None = None  # True for a group's second (third) statement slot, which starts empty
    gp: object | None = None  # a fitted generalized product (algebra.CopulaProduct) instead of a t-norm by name
    # threshold columns that can be cut again on other rows: (column, x on all rows, min leaf) (iba.fold_safe)
    refit: list | None = None

    def is_extra(self, g: int) -> bool:
        return bool(self.extra and self.extra[g])

    def with_statements(self, k: int) -> PredicateSpace:
        """The same predicates with ``k`` statement slots per group: slot 2 of group "air" is "air (2)"."""
        if k <= 1:
            return self
        groups, members, extra = [], [], []
        for g, name in enumerate(self.groups):
            for s in range(k):
                groups.append(name if s == 0 else f"{name} ({s + 1})")
                members.append(list(self.members[g]))
                extra.append(s > 0)
        return PredicateSpace(self.P, self.names, groups, members, extra, self.gp, self.refit)

    def with_copula(self, tnorm: str, rows: np.ndarray | None = None) -> PredicateSpace:
        """The same space with the generalized product fitted on ``rows`` when ``tnorm`` is a copula (else as is)."""
        from .algebra import COPULAS, CopulaProduct

        if tnorm not in COPULAS:
            return self
        P = self.P if rows is None else self.P[rows]
        return PredicateSpace(
            self.P, self.names, self.groups, self.members, self.extra, CopulaProduct(P, tnorm), self.refit
        )

    def features(self, sol: Solution, tnorm: str = "product", rows: np.ndarray | None = None) -> np.ndarray:
        P = self.P if rows is None else self.P[rows]
        cols = []
        for g, lits in enumerate(sol):
            if lits is None:
                continue
            idx = self.members[g]
            a = [idx[j] for j, pos in lits if pos]
            n = [idx[j] for j, pos in lits if not pos]
            cols.append(conjunction(P, a, n, tnorm, self.gp))
        return np.column_stack(cols) if cols else np.zeros((len(P), 0))

    def describe(self, sol: Solution) -> dict[str, str]:
        out = {}
        for g, lits in enumerate(sol):
            if lits is None:
                continue
            parts = [
                _literal_text(self.names[self.members[g][j]], pos)
                for j, pos in sorted(lits, key=lambda x: (not x[1], x[0]))
            ]
            out[self.groups[g]] = " AND ".join(parts)
        return out

    def to_dict(self, sol: Solution) -> dict[str, dict[str, list[str]]]:
        out = {}
        for g, lits in enumerate(sol):
            if lits is None:
                continue
            out[self.groups[g]] = {
                "asserted": [self.names[self.members[g][j]] for j, pos in sorted(lits) if pos],
                "negated": [self.names[self.members[g][j]] for j, pos in sorted(lits) if not pos],
            }
        return out

    def from_dict(self, formula: dict[str, dict[str, list[str]]], base_of: dict[str, str] | None = None) -> Solution:
        """Solution from ``{group: {asserted: [...], negated: [...]}}``; names may be base columns
        (mapped to their first derived predicate) when ``base_of`` is given."""
        sol: list[GroupSol] = []
        for g, name in enumerate(self.groups):
            spec = formula.get(name)
            if not spec:
                sol.append(None)
                continue
            lits = set()
            local = {self.names[i]: j for j, i in enumerate(self.members[g])}
            for pos, key in ((True, "asserted"), (False, "negated")):
                for col in spec.get(key, []):
                    j = local.get(col)
                    if j is None and base_of is not None:
                        j = next((jj for nm, jj in local.items() if base_of.get(nm) == col), None)
                    if j is not None:
                        lits.add((j, pos))
            sol.append(frozenset(lits) if lits else None)
        return tuple(sol)


def limit(max_literals, g: int) -> int:
    """Literal limit of group ``g``: one number for all groups, or one number per group."""
    return int(max_literals) if isinstance(max_literals, (int, np.integer)) else int(max_literals[g])


def literal_limits(rule, sizes: list[int], cap: int = 6) -> tuple[int, ...]:
    """Per-group literal limits from a rule and each group's number of distinct variables.

    ``sqrt``: ceil(sqrt(n)), ``log2``: 1 + floor(log2(n)); both at least 1 and at most ``cap`` (and n).
    A number gives the same limit to every group."""
    import math

    out = []
    for n in sizes:
        n = max(int(n), 1)
        if rule == "sqrt":
            k = math.ceil(math.sqrt(n))
        elif rule == "log2":
            k = 1 + int(math.floor(math.log2(n)))
        else:
            k = int(rule)
        out.append(max(1, min(k, cap, n)) if isinstance(rule, str) else max(1, k))
    return tuple(out)


def n_literals(sol: Solution) -> int:
    return sum(len(s) for s in sol if s is not None)


def association(z: np.ndarray, y: np.ndarray, task: str) -> float:
    """Signed strength of the link between a predicate and the target.

    Spearman correlation for numeric and binary targets; for multiclass the correlation ratio
    (eta, always >= 0) of the ranks, since a direction is not defined."""
    from scipy.stats import rankdata

    zr = rankdata(z)
    if task == "multiclass":
        classes, inv = np.unique(y, return_inverse=True)
        means = np.bincount(inv, weights=zr) / np.bincount(inv)
        between = np.sum(np.bincount(inv) * (means - zr.mean()) ** 2)
        total = np.sum((zr - zr.mean()) ** 2)
        return float(np.sqrt(between / total)) if total > 0 else 0.0
    yr = rankdata(y)
    if zr.std() == 0 or yr.std() == 0:
        return 0.0
    return float(np.corrcoef(zr, yr)[0, 1])


def correlation_init(
    space: PredicateSpace,
    y: np.ndarray,
    task: str,
    max_literals: int = 2,
    tnorm: str = "product",
    min_gain: float = 0.02,
) -> Solution:
    """Greedy statistics-informed formula: per group the most associated literal, then extra
    literals while the conjunction's association grows by at least ``min_gain`` (relative)."""
    sol: list[GroupSol] = []
    for g in range(len(space.groups)):
        if space.is_extra(g):  # a second statement is for the search to add
            sol.append(None)
            continue
        idx = space.members[g]
        best_lits, best = None, 0.0
        for j in range(len(idx)):
            r = association(space.P[:, idx[j]], y, task)
            if abs(r) > best:
                best, best_lits = abs(r), frozenset([(j, r >= 0 or task == "multiclass")])
        if best_lits is None:
            sol.append(None)
            continue
        while len(best_lits) < limit(max_literals, g):
            used = {j for j, _ in best_lits}
            cand = None
            for j in range(len(idx)):
                if j in used:
                    continue
                for pos in (True, False):
                    lits = best_lits | {(j, pos)}
                    z = space.features(tuple(lits if k == g else None for k in range(len(space.groups))), tnorm)[:, 0]
                    r = abs(association(z, y, task))
                    if r > best * (1 + min_gain) and (cand is None or r > cand[0]):
                        cand = (r, lits)
            if cand is None:
                break
            best, best_lits = cand
        sol.append(best_lits)
    return tuple(sol)


def correlation_init_shared(
    space: PredicateSpace, Y: np.ndarray, max_literals: int = 2, tnorm: str = "product", min_gain: float = 0.02
) -> Solution:
    """:func:`correlation_init` for several labels at once (columns of ``Y``): a literal's strength is its mean
    absolute association over the labels, and its direction the one the strongest associations agree on (each
    label's weight on the statement can still take either sign)."""

    def strength(z: np.ndarray) -> tuple[float, float]:
        r = np.array([association(z, Y[:, k], "binary") for k in range(Y.shape[1])])
        return float(np.mean(np.abs(r))), float(np.sum(r * np.abs(r)))

    sol: list[GroupSol] = []
    for g in range(len(space.groups)):
        if space.is_extra(g):
            sol.append(None)
            continue
        idx = space.members[g]
        best_lits, best = None, 0.0
        for j in range(len(idx)):
            m, d = strength(space.P[:, idx[j]])
            if m > best:
                best, best_lits = m, frozenset([(j, d >= 0)])
        if best_lits is None:
            sol.append(None)
            continue
        while len(best_lits) < limit(max_literals, g):
            used = {j for j, _ in best_lits}
            cand = None
            for j in range(len(idx)):
                if j in used:
                    continue
                for pos in (True, False):
                    lits = best_lits | {(j, pos)}
                    z = space.features(tuple(lits if k == g else None for k in range(len(space.groups))), tnorm)[:, 0]
                    m = strength(z)[0]
                    if m > best * (1 + min_gain) and (cand is None or m > cand[0]):
                        cand = (m, lits)
            if cand is None:
                break
            best, best_lits = cand
        sol.append(best_lits)
    return tuple(sol)


def random_solution(
    space: PredicateSpace, rng: np.random.Generator, max_literals: int = 2, p_on: float = 0.8
) -> Solution:
    sol: list[GroupSol] = []
    for g, idx in enumerate(space.members):
        if rng.random() > p_on:
            sol.append(None)
            continue
        k = int(rng.integers(1, min(limit(max_literals, g), len(idx)) + 1))
        js = rng.choice(len(idx), size=k, replace=False)
        sol.append(frozenset((int(j), bool(rng.random() < 0.5)) for j in js))
    return tuple(sol)


def empty_solution(space: PredicateSpace) -> Solution:
    return tuple(None for _ in space.groups)
