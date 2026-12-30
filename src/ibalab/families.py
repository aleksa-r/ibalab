"""Regression families for the linear model on top, next to ridge and logistic regression.

``estimator.family`` picks the one that matches a numeric target:

``poisson``  counts: log of the expected count is linear in the inputs.
``ordinal``  ordered grades: proportional odds (McCullagh, 1980), one weight per input and one cut per pair of
             neighbouring grades.
``cox``      time to an event: proportional hazards (Cox, 1972) with Breslow's baseline. With ``horizon`` = h, rows
             whose time is h or more are censored at h ("still running after h"). Rows censored at a time of their
             own are not supported.

Every model minimises its mean negative log-likelihood + ||w||^2 / (2 C n), the same meaning of ``C`` as in logistic
regression, and ``predict`` returns the expected value of the target: the expected count, the expected grade, or the
expected time up to the horizon, E[min(T, h)] (the area under the survival curve). So squared error compares them
with ridge regression or boosted trees fitted to the same target. A positive weight always raises the prediction: for
``cox`` it is minus the usual log hazard ratio, so a statement with a positive weight says "lasts longer".
"""

from __future__ import annotations

import numpy as np
from scipy.optimize import minimize
from scipy.special import expit
from sklearn.base import BaseEstimator, RegressorMixin


def make_family(family: str, params: dict):
    allowed = {"C", "lasso_C"} | ({"horizon"} if family == "cox" else set())  # lasso_C: the lasso representation's
    unknown = set(params) - allowed
    if unknown:
        raise ValueError(f"estimator.params {sorted(unknown)} unknown to family {family!r}")
    C = float(params.get("C", 1.0))
    if family == "poisson":
        return Poisson(C)
    if family == "ordinal":
        return Ordinal(C)
    if family == "cox":
        return Cox(C, params.get("horizon"))
    raise ValueError(f"unknown family {family!r}")


def _minimise(fun, x0: np.ndarray) -> np.ndarray:
    r = minimize(fun, x0, jac=True, method="L-BFGS-B", options={"maxiter": 2000, "maxfun": 4000, "gtol": 1e-7})
    if not np.all(np.isfinite(r.x)):
        raise FloatingPointError("the model on top did not converge")
    return r.x


class Poisson(RegressorMixin, BaseEstimator):
    def __init__(self, C: float = 1.0):
        self.C = C

    def fit(self, X: np.ndarray, y: np.ndarray) -> Poisson:
        from sklearn.linear_model import PoissonRegressor

        y = np.asarray(y, float)
        if y.min() < 0:
            raise ValueError("a count target cannot be negative")
        m = PoissonRegressor(alpha=1.0 / (self.C * len(y)), max_iter=2000, tol=1e-7).fit(X, y)
        self.coef_, self.intercept_ = m.coef_, float(m.intercept_)
        return self

    def predict(self, X: np.ndarray) -> np.ndarray:
        return np.exp(np.clip(self.intercept_ + X @ self.coef_, -50, 50))


class Ordinal(RegressorMixin, BaseEstimator):
    def __init__(self, C: float = 1.0):
        self.C = C

    def fit(self, X: np.ndarray, y: np.ndarray) -> Ordinal:
        self.levels_, k = np.unique(np.asarray(y, float), return_inverse=True)
        n, p, m = len(k), X.shape[1], len(self.levels_) - 1  # m cuts between m + 1 grades
        if m > 100:
            raise ValueError(f"{m + 1} different grades: not an ordered-grade target")
        lam = 1.0 / (self.C * n)
        first, last = k == 0, k == m

        def cuts(a):  # increasing cuts: the first one free, then positive steps
            return np.cumsum(np.concatenate([a[:1], np.exp(a[1:])]))

        def loss(v):
            a, w = v[:m], v[m:]
            th, eta = cuts(a), X @ w
            up = np.where(last, 0.0, th[np.minimum(k, m - 1)] - eta)
            lo = np.where(first, 0.0, th[np.maximum(k - 1, 0)] - eta)
            Fu, Fl = np.where(last, 1.0, expit(up)), np.where(first, 0.0, expit(lo))
            pr = np.maximum(Fu - Fl, 1e-300)
            fu, fl = np.where(last, 0.0, Fu * (1 - Fu)), np.where(first, 0.0, Fl * (1 - Fl))
            gu, gl = fu / pr, fl / pr
            g_w = X.T @ (gu - gl) / n + lam * w
            g_th = np.zeros(m)
            np.add.at(g_th, k[~last], -gu[~last])
            np.add.at(g_th, k[~first] - 1, gl[~first])
            tail = np.cumsum(g_th[::-1])[::-1] / n  # d cut_j / d a_i is 1 (i = 0) or exp(a_i) for every j >= i
            g_a = tail * np.concatenate([[1.0], np.exp(a[1:])])
            return -np.mean(np.log(pr)) + 0.5 * lam * w @ w, np.concatenate([g_a, g_w])

        share = np.cumsum(np.bincount(k, minlength=m + 1))[:-1] / n
        th0 = np.log(share / (1 - share))
        v = _minimise(loss, np.concatenate([th0[:1], np.log(np.maximum(np.diff(th0), 1e-3)), np.zeros(p)]))
        self.cuts_, self.coef_ = cuts(v[:m]), v[m:]
        return self

    def predict_proba(self, X: np.ndarray) -> np.ndarray:
        """Probability of every grade (columns in the order of ``levels_``)."""
        below = expit(self.cuts_[None, :] - (X @ self.coef_)[:, None])
        return np.diff(np.column_stack([np.zeros(len(X)), below, np.ones(len(X))]), axis=1)

    def predict(self, X: np.ndarray) -> np.ndarray:
        return self.predict_proba(X) @ self.levels_


class Cox(RegressorMixin, BaseEstimator):
    def __init__(self, C: float = 1.0, horizon: float | None = None):
        self.C, self.horizon = C, None if horizon is None else float(horizon)

    def fit(self, X: np.ndarray, y: np.ndarray) -> Cox:
        t = np.asarray(y, float)
        if t.min() < 0:
            raise ValueError("a time to an event cannot be negative")
        event = np.ones(len(t), bool) if self.horizon is None else t < self.horizon
        if not event.any():
            raise ValueError("no event before the horizon in the training rows")
        self.end_ = float(t.max()) if self.horizon is None else self.horizon
        t = np.minimum(t, self.end_)
        order = np.argsort(-t, kind="stable")  # longest times first: a risk set is then a prefix of the rows
        X, t, event = X[order], t[order], event[order]
        times, start = np.unique(-t, return_index=True)  # one entry per distinct time, longest first
        d = np.add.reduceat(event.astype(float), start)
        n, lam = len(t), 1.0 / (self.C * len(t))
        x_events = X[event].sum(0)

        def risk(w):
            eta = X @ w
            top = eta.max()
            r = np.exp(eta - top)
            return top, r, np.cumsum(np.add.reduceat(r, start))

        def loss(w):
            top, r, s0 = risk(w)
            s1 = np.cumsum(np.add.reduceat(r[:, None] * X, start, axis=0), axis=0)
            nll = -(x_events @ w) + d @ (np.log(s0) + top)
            g = -x_events + (d / s0) @ s1
            return nll / n + 0.5 * lam * w @ w, g / n + lam * w

        w = _minimise(loss, np.zeros(X.shape[1]))
        self.coef_ = -w
        top, _, s0 = risk(w)
        self.times_ = -times[::-1]
        self.log_top_, self.cum_hazard_ = top, np.cumsum((d / s0)[::-1])
        return self

    def survival(self, X: np.ndarray) -> np.ndarray:
        """P(T > t) for every row and every time in ``times_``."""
        scale = np.exp(np.clip(-(X @ self.coef_) - self.log_top_, -700, 50))
        return np.exp(-scale[:, None] * self.cum_hazard_[None, :])

    def predict(self, X: np.ndarray) -> np.ndarray:
        width = np.diff(np.append(self.times_, self.end_))  # the survival curve is flat between event times
        out = np.empty(len(X))
        for a in range(0, len(X), 20000):
            out[a : a + 20000] = self.survival(X[a : a + 20000]) @ width
        return out + self.times_[0]  # nobody fails before the first time
