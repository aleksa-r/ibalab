"""Interpolative Boolean Algebra: graded predicates and generalized Boolean polynomials.

Ported from ``iba-interpretable`` (``iba.algebra``), where the theory is documented in full
(Radojević 2000, 2008). In short: a *predicate* is "attribute is high", a number in [0, 1];
a *literal* is a predicate or its negation ``1 - x``; a *formula* of a group is a conjunction
of literals, whose value is computed on the structural level by inclusion-exclusion over the
negated literals with a generalized product (GP):

    product   x * y        independent attributes (default; the sum factorises)
    minimum   min(x, y)    positively dependent attributes (one quantity measured twice)
"""

from __future__ import annotations

from collections.abc import Sequence
from itertools import combinations

import numpy as np

TNORMS = ("product", "minimum")
COPULAS = ("copula", "gumbel")  # generalized products fitted to the training rows (CopulaProduct)


def generalized_product(X: np.ndarray, cols: Sequence[int], tnorm: str = "product") -> np.ndarray:
    """GP of the predicates in ``cols`` (columns of X); the empty product is 1."""
    X = np.asarray(X, dtype=np.float64)
    if len(cols) == 0:
        return np.ones(X.shape[0])
    M = X[:, list(cols)]
    if tnorm == "product":
        return np.prod(M, axis=1)
    if tnorm == "minimum":
        return M.min(axis=1)
    raise ValueError(f"unknown t-norm {tnorm!r}; choose from {TNORMS}")


def conjunction(
    X: np.ndarray, asserted: Sequence[int], negated: Sequence[int], tnorm: str = "product", gp=None
) -> np.ndarray:
    """``AND_{i in asserted} x_i AND AND_{j in negated} NOT x_j`` as a generalized Boolean polynomial
    (with ``gp``, a fitted :class:`CopulaProduct`, as the generalized product)."""
    if gp is not None:
        return gp.conjunction(X, asserted, negated)
    X = np.asarray(X, dtype=np.float64)
    asserted, negated = list(asserted), list(negated)
    if set(asserted) & set(negated):
        return np.zeros(X.shape[0])  # x AND NOT x is structurally 0 in IBA
    if tnorm == "product":
        a = np.prod(X[:, asserted], axis=1) if asserted else np.ones(X.shape[0])
        n = np.prod(1.0 - X[:, negated], axis=1) if negated else np.ones(X.shape[0])
        return a * n
    out = np.zeros(X.shape[0])
    for r in range(len(negated) + 1):
        for T in combinations(negated, r):
            out += (-1) ** r * generalized_product(X, asserted + list(T), tnorm)
    return np.clip(out, 0.0, 1.0)


class PredicateScaler:
    """Maps raw columns to predicates in [eps, 1 - eps], fitted on training rows only.

    ``minmax``: linear between the training minimum and maximum (the published method);
    ``rank``: empirical CDF of the training values (robust to outliers, "high" = upper quantiles).
    """

    def __init__(self, method: str = "rank", eps: float = 0.01, crisp=None):
        if method not in ("minmax", "rank"):
            raise ValueError(f"unknown scaling {method!r}")
        self.method, self.eps = method, eps
        # crisp columns (0/1 indicators of a categorical level) keep their truth value: 0 -> eps, 1 -> 1 - eps
        self.crisp = None if crisp is None or not np.any(crisp) else np.asarray(crisp, bool)

    def fit(self, X: np.ndarray) -> PredicateScaler:
        X = np.asarray(X, dtype=np.float64)
        if self.method == "minmax":
            self.lo_, self.hi_ = np.nanmin(X, axis=0), np.nanmax(X, axis=0)
        else:
            self.sorted_ = [np.sort(c[np.isfinite(c)]) for c in X.T]
        return self

    def transform(self, X: np.ndarray) -> np.ndarray:
        X = np.asarray(X, dtype=np.float64)
        e = self.eps
        if self.method == "minmax":
            rng = np.where(self.hi_ > self.lo_, self.hi_ - self.lo_, 1.0)
            Z = e + (1 - 2 * e) * (X - self.lo_) / rng
        else:
            Z = np.empty_like(X)
            for j, s in enumerate(self.sorted_):
                n = max(len(s), 1)
                lo = np.searchsorted(s, X[:, j], side="left")
                hi = np.searchsorted(s, X[:, j], side="right")
                Z[:, j] = e + (1 - 2 * e) * (lo + 0.5 * (hi - lo)) / n
        if self.crisp is not None:
            Z[:, self.crisp] = e + (1 - 2 * e) * np.clip(X[:, self.crisp], 0.0, 1.0)
        Z = np.where(np.isfinite(X) & np.isfinite(Z), Z, 0.5)  # a missing value is "neither high nor low"
        return np.clip(Z, e, 1 - e)

    def fit_transform(self, X: np.ndarray) -> np.ndarray:
        return self.fit(X).transform(X)


class CopulaProduct:
    """A generalized product fitted to the training rows: the attributes' own copula.

    With rank attributes every attribute is uniform on the training rows, and a generalized product of k attributes
    that is a k-dimensional copula C gives each conjunction a probability reading:
    ``x high AND y high`` = C(x, y) = the share of training rows that lie at or below this row in both attributes,
    ``x high AND NOT y high`` = x - C(x, y) = the share below in x and above in y. The product is the copula of
    independent attributes and the minimum that of attributes that move together perfectly; this class uses the
    dependence the training rows show instead:

    ``copula``  the empirical copula on a grid (``2^18`` cells at most per statement), read between grid points by
                multilinear interpolation (a checkerboard copula, so the inclusion-exclusion of negations stays >= 0);
    ``gumbel``  the Gumbel copula, ``exp(-(sum (-ln u)^theta)^(1/theta))``, with ``theta = 1 / (1 - tau)`` from the
                mean pairwise Kendall tau of the statement's attributes on the training rows (tau <= 0 gives the
                product); one theta per statement, so that all terms of its inclusion-exclusion share one copula.

    A statement of one attribute is the attribute itself (as with every generalized product). The grids of the last
    ``max_cached`` statements are kept (a few MB each; per-class formulas hold one product per class).
    """

    MAX_CELLS = 2**18

    def __init__(self, P_train: np.ndarray, kind: str = "copula", max_cached: int = 24):
        from scipy.stats import rankdata

        if kind not in ("copula", "gumbel"):
            raise ValueError(f"unknown copula {kind!r}")
        P_train = np.asarray(P_train, dtype=np.float64)
        n = max(len(P_train), 1)
        self.kind = kind
        self.U = (rankdata(P_train, axis=0) - 0.5) / n  # pseudo-observations, uniform on (0, 1)
        self._grids: dict = {}
        self._max_cached = max_cached
        if kind == "gumbel":
            from scipy.stats import norm

            Zs = norm.ppf(np.clip(self.U, 1e-6, 1 - 1e-6))
            r = np.corrcoef(Zs, rowvar=False) if Zs.shape[1] > 1 else np.ones((1, 1))
            self.tau = (2 / np.pi) * np.arcsin(np.clip(np.nan_to_num(r), -1, 1))  # Kendall tau of a normal copula

    def _grid(self, atoms: tuple[int, ...]):
        from scipy.interpolate import RegularGridInterpolator

        if atoms in self._grids:
            return self._grids[atoms]
        k = len(atoms)
        b = max(2, min(64, int(self.MAX_CELLS ** (1 / k)) - 1))
        H, _ = np.histogramdd(self.U[:, list(atoms)], bins=b, range=[(0.0, 1.0)] * k)
        for ax in range(k):
            H = np.cumsum(H, axis=ax)
        H = np.pad(H / max(len(self.U), 1), [(1, 0)] * k)
        g = np.linspace(0.0, 1.0, b + 1)
        f = RegularGridInterpolator((g,) * k, H, method="linear", bounds_error=False, fill_value=None)
        if len(self._grids) >= self._max_cached:
            self._grids.pop(next(iter(self._grids)))
        self._grids[atoms] = f
        return f

    def _theta(self, atoms: tuple[int, ...]) -> float:
        pairs = [self.tau[i, j] for a, i in enumerate(atoms) for j in atoms[a + 1 :]]
        tau = float(np.clip(np.mean(pairs) if pairs else 0.0, 0.0, 0.95))
        return 1.0 / (1.0 - tau)

    def conjunction(self, X: np.ndarray, asserted, negated) -> np.ndarray:
        X = np.asarray(X, dtype=np.float64)
        asserted, negated = list(asserted), list(negated)
        if set(asserted) & set(negated):
            return np.zeros(X.shape[0])
        atoms = tuple(sorted(asserted + negated))
        if len(atoms) == 0:
            return np.ones(X.shape[0])
        if len(atoms) == 1:
            x = X[:, atoms[0]]
            return x if asserted else 1.0 - x
        pos = {a: i for i, a in enumerate(atoms)}
        if self.kind == "gumbel":
            theta = self._theta(atoms)
            L = (-np.log(np.clip(X[:, list(atoms)], 1e-12, 1.0))) ** theta
        else:
            f = self._grid(atoms)
            V = np.clip(X[:, list(atoms)], 0.0, 1.0)
        out = np.zeros(X.shape[0])
        for r in range(len(negated) + 1):
            for T in combinations(negated, r):
                on = [pos[a] for a in asserted + list(T)]
                if not on:
                    term = np.ones(X.shape[0])
                elif self.kind == "gumbel":
                    term = np.exp(-(L[:, on].sum(axis=1) ** (1.0 / theta)))
                else:
                    pt = np.ones_like(V)  # attributes outside the term are set to 1 (marginalised)
                    pt[:, on] = V[:, on]
                    term = f(pt)
                out += (-1) ** r * term
        return np.clip(out, 0.0, 1.0)
