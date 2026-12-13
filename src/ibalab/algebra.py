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


def conjunction(X: np.ndarray, asserted: Sequence[int], negated: Sequence[int], tnorm: str = "product") -> np.ndarray:
    """``AND_{i in asserted} x_i AND AND_{j in negated} NOT x_j`` as a generalized Boolean polynomial."""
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

    def __init__(self, method: str = "rank", eps: float = 0.01):
        if method not in ("minmax", "rank"):
            raise ValueError(f"unknown scaling {method!r}")
        self.method, self.eps = method, eps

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
        Z = np.where(np.isfinite(X) & np.isfinite(Z), Z, 0.5)  # a missing value is "neither high nor low"
        return np.clip(Z, e, 1 - e)

    def fit_transform(self, X: np.ndarray) -> np.ndarray:
        return self.fit(X).transform(X)
