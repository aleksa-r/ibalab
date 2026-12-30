"""Estimators on top of a representation, with one interface for every task.

``fit(Z, y)``; ``predict(Z)`` returns predictions for regression, P(positive) for binary and
anomaly, and a (rows x classes) probability matrix for multiclass (columns = ``classes_``).
All run single-threaded so that studies can run in parallel processes.
"""

from __future__ import annotations

import os
from typing import Any

import numpy as np

DEFAULTS: dict[str, dict[str, Any]] = {
    "lightgbm": {
        "n_estimators": 300,
        "learning_rate": 0.05,
        "num_leaves": 15,
        "min_child_samples": 20,
        "subsample": 0.8,
        "subsample_freq": 1,
        "colsample_bytree": 0.8,
        "reg_lambda": 1.0,
    },
    "xgboost": {
        "n_estimators": 300,
        "learning_rate": 0.05,
        "max_depth": 4,
        "min_child_weight": 5,
        "subsample": 0.8,
        "colsample_bytree": 0.8,
        "reg_lambda": 1.0,
        "tree_method": "hist",
    },
}


def logistic_regression(C: float = 1.0, **kw):
    """LogisticRegression with inverse regularisation ``C`` on every scikit-learn version
    (1.10 renamed it to ``alpha = 1 / C``)."""
    import inspect

    from sklearn.linear_model import LogisticRegression

    if "alpha" in inspect.signature(LogisticRegression).parameters:
        return LogisticRegression(alpha=1.0 / C, **kw)
    if kw.get("l1_ratio") == 1.0:  # older versions select the lasso penalty by name
        kw = {k: v for k, v in kw.items() if k != "l1_ratio"} | {"penalty": "l1"}
    return LogisticRegression(C=C, **kw)


def _patch_gplearn() -> None:
    """gplearn 0.4.2 calls BaseEstimator._validate_data, which scikit-learn 1.6 removed; route it to the public
    sklearn.utils.validation.validate_data (same behaviour)."""
    from gplearn.genetic import BaseSymbolic

    if hasattr(BaseSymbolic, "_validate_data"):
        return
    from sklearn.utils.validation import validate_data

    def _validate_data(self, X="no_validation", y="no_validation", reset=True, **kw):
        return validate_data(self, X, y, reset=reset, **kw)

    BaseSymbolic._validate_data = _validate_data


class Estimator:
    def __init__(
        self, name: str, task: str, params: dict[str, Any] | None = None, seed: int = 0, family: str = "auto"
    ):
        self.name, self.task, self.params, self.seed, self.family = name, task, dict(params or {}), seed, family

    def _model(self):
        clf = self.task != "regression"
        if self.name == "linear":
            from sklearn.linear_model import RidgeCV
            from sklearn.pipeline import make_pipeline
            from sklearn.preprocessing import StandardScaler

            if self.family != "auto":
                from .families import make_family

                return make_pipeline(StandardScaler(), make_family(self.family, self.params))
            if not clf:
                return make_pipeline(StandardScaler(), RidgeCV(alphas=np.logspace(-3, 3, 13)))
            return make_pipeline(StandardScaler(), logistic_regression(C=self.params.get("C", 1.0), max_iter=2000))
        if self.name == "lightgbm":
            import lightgbm as lgb

            p = {**DEFAULTS["lightgbm"], **self.params, "random_state": self.seed, "n_jobs": 1, "verbose": -1}
            return lgb.LGBMClassifier(**p) if clf else lgb.LGBMRegressor(**p)
        if self.name == "isolation_forest":
            from sklearn.ensemble import IsolationForest

            return IsolationForest(n_estimators=200, random_state=self.seed, n_jobs=1, **self.params)
        if self.name == "xgboost":
            import xgboost as xgb

            p = {**DEFAULTS["xgboost"], **self.params, "random_state": self.seed, "n_jobs": 1}
            return xgb.XGBClassifier(**p) if clf else xgb.XGBRegressor(**p)
        # interpretable benchmarks (see docs/results): EBM, a shallow decision tree, RuleFit
        if self.name == "ebm":
            from interpret.glassbox import ExplainableBoostingClassifier, ExplainableBoostingRegressor

            # lighter than interpret's defaults (14 bags, 5x interactions), which take tens of minutes per split
            # on 30k rows; still a GA2M with ten pairwise interactions. IBALAB_EBM_JOBS sets its processes.
            p = {
                "outer_bags": 4,
                "interactions": 10,
                "n_jobs": int(os.environ.get("IBALAB_EBM_JOBS", "1")),
                **self.params,
                "random_state": self.seed,
            }
            return ExplainableBoostingClassifier(**p) if clf else ExplainableBoostingRegressor(**p)
        if self.name == "ebm_full":  # interpret's own defaults (14 bags, interactions as the library chooses)
            from interpret.glassbox import ExplainableBoostingClassifier, ExplainableBoostingRegressor

            p = {"n_jobs": int(os.environ.get("IBALAB_EBM_JOBS", "1")), **self.params, "random_state": self.seed}
            return ExplainableBoostingClassifier(**p) if clf else ExplainableBoostingRegressor(**p)
        if self.name == "tree":
            from sklearn.tree import DecisionTreeClassifier, DecisionTreeRegressor

            p = {"max_depth": 4, "min_samples_leaf": 50, **self.params, "random_state": self.seed}
            return DecisionTreeClassifier(**p) if clf else DecisionTreeRegressor(**p)
        if self.name == "rulefit":
            if self.task == "multiclass":
                raise ValueError("rulefit supports regression and binary tasks only")
            from imodels import RuleFitClassifier, RuleFitRegressor

            p = {"max_rules": 30, **self.params, "random_state": self.seed}
            return RuleFitClassifier(**p) if clf else RuleFitRegressor(**p)
        if self.name == "symreg":  # genetic-programming symbolic regression (gplearn)
            if self.task == "multiclass":
                raise ValueError("symreg supports regression and binary tasks only")
            _patch_gplearn()
            from gplearn.genetic import SymbolicClassifier, SymbolicRegressor

            p = {
                "population_size": 1000,
                "generations": 20,
                "parsimony_coefficient": 0.001,
                "function_set": ("add", "sub", "mul", "div", "max", "min"),
                "n_jobs": 1,
                **{k: v for k, v in self.params.items() if k != "max_rows"},
                "random_state": self.seed,
            }
            return SymbolicClassifier(**p) if clf else SymbolicRegressor(**p)
        raise ValueError(f"unknown estimator {self.name!r}")

    def fit(self, Z: np.ndarray, y: np.ndarray) -> Estimator:
        if self.name == "frozen":  # weights given, nothing learned: prediction = intercept + Z @ weights
            self.constant_ = False
            self.w_ = np.asarray(self.params.get("weights", []), dtype=float)
            self.b_ = float(self.params.get("intercept", 0.0))
            if len(self.w_) != Z.shape[1]:
                raise ValueError(f"frozen model has {len(self.w_)} weights for {Z.shape[1]} inputs")
            return self
        self.constant_ = Z.shape[1] == 0
        if self.task == "multiclass":
            self.classes_, y_enc = np.unique(y, return_inverse=True)
        else:
            y_enc = y
        if self.constant_ or (self.task != "regression" and len(np.unique(y_enc)) < 2):
            self.constant_ = True
            if self.task == "regression":
                self.mean_ = float(np.mean(y))
            elif self.task == "multiclass":
                self.prior_ = np.bincount(y_enc, minlength=len(self.classes_)) / len(y_enc)
            else:
                self.mean_ = float(np.mean(y_enc))
            return self
        if self.name == "isolation_forest":  # unsupervised: ignores the labels
            self.model_ = self._model().fit(Z)
            self.train_scores_ = np.sort(-self.model_.score_samples(Z))
            return self
        if self.name == "symreg":  # the evolution is slow: fit on at most max_rows training rows (seeded sample)
            cap = int(self.params.get("max_rows", 5000))
            if len(Z) > cap:
                keep = np.sort(np.random.default_rng(self.seed).choice(len(Z), cap, replace=False))
                Z, y_enc = Z[keep], np.asarray(y_enc)[keep]
        self.model_ = self._model().fit(Z, y_enc)
        if self.task == "multiclass":
            self.model_classes_ = self._final().classes_
        return self

    def _final(self):
        return self.model_[-1] if hasattr(self.model_, "steps") else self.model_

    def predict(self, Z: np.ndarray) -> np.ndarray:
        n = len(Z)
        if self.name == "frozen":
            score = self.b_ + Z @ self.w_
            if self.task == "regression":
                return score
            return 1.0 / (1.0 + np.exp(-np.clip(score, -500, 500)))
        if self.constant_:
            if self.task == "multiclass":
                return np.tile(self.prior_, (n, 1))
            return np.full(n, self.mean_)
        if self.task == "regression":
            return self.model_.predict(Z)
        if self.name == "isolation_forest":  # anomaly score as its rank among the training scores
            s = -self.model_.score_samples(Z)
            return np.clip(np.searchsorted(self.train_scores_, s) / len(self.train_scores_), 1e-4, 1 - 1e-4)
        proba = self.model_.predict_proba(Z)
        if self.name == "tree":  # leaves can be pure: shrink towards uniform so log loss stays finite
            proba = 0.99 * proba + 0.01 / proba.shape[1]
        if self.task == "multiclass":
            out = np.zeros((n, len(self.classes_)))
            out[:, self.model_classes_] = proba
            return out
        return proba[:, 1]

    def raw_linear(self) -> tuple[np.ndarray, float] | None:
        """Weights and intercept of a fitted linear model on its unstandardised inputs (regression, binary, anomaly):
        the standardisation folded into the coefficients, so that ``intercept + Z @ weights`` is the model's linear
        score (through the logistic function for classes). These are the weights a frozen model takes."""
        if self.name != "linear" or self.constant_ or self.task == "multiclass" or self.family != "auto":
            return None
        scaler, model = self.model_[0], self.model_[-1]
        coef = np.atleast_2d(model.coef_)[0]
        w = coef / scaler.scale_
        b = float(np.atleast_1d(model.intercept_)[0] - np.sum(w * scaler.mean_))
        return w, b

    def contributions(self, Z: np.ndarray) -> np.ndarray | None:
        """Linear models: per-feature contribution ``coef * standardised value`` (rows x features
        for regression/binary; rows x features x classes for multiclass)."""
        if self.name != "linear" or self.constant_:
            return None
        scaler, model = self.model_[0], self.model_[-1]
        Zs = scaler.transform(Z)
        coef = np.atleast_2d(model.coef_)
        if self.task == "multiclass":
            return Zs[:, :, None] * coef.T[None, :, :]
        return Zs * coef[0]


def quick_loss(task: str):
    """Fast loss used inside the formula search: closed-form ridge (regression) or a few
    Newton steps of L2-logistic regression; least squares on one-hot classes with the Brier score for multiclass."""

    def ridge(Ztr, ytr, Zva, yva):
        if Ztr.shape[1] == 0:
            return float(np.mean((yva - ytr.mean()) ** 2))
        mu, sd = Ztr.mean(0), Ztr.std(0) + 1e-9
        A = np.column_stack([np.ones(len(Ztr)), (Ztr - mu) / sd])
        lam = np.eye(A.shape[1]) * 1.0
        lam[0, 0] = 0
        beta = np.linalg.solve(A.T @ A + lam, A.T @ ytr)
        pred = np.column_stack([np.ones(len(Zva)), (Zva - mu) / sd]) @ beta
        return float(np.mean((yva - pred) ** 2))

    def logistic(Ztr, ytr, Zva, yva):
        eps = 1e-6
        if Ztr.shape[1] == 0 or len(np.unique(ytr)) < 2:
            p = np.clip(ytr.mean(), eps, 1 - eps)
            return float(-np.mean(yva * np.log(p) + (1 - yva) * np.log(1 - p)))
        mu, sd = Ztr.mean(0), Ztr.std(0) + 1e-9
        m = logistic_regression(C=1.0, max_iter=200).fit((Ztr - mu) / sd, ytr)
        p = np.clip(m.predict_proba((Zva - mu) / sd)[:, 1], eps, 1 - eps)
        return float(-np.mean(yva * np.log(p) + (1 - yva) * np.log(1 - p)))

    def multiclass_brier(Ztr, ytr, Zva, yva):
        # Least squares on one-hot classes (closed form) scored by the Brier score: a fast, smooth proxy
        # for the multinomial log loss that ranks candidate formulas in the same way.
        classes = np.unique(ytr)
        Ytr = (ytr[:, None] == classes[None, :]).astype(float)
        Yva = (yva[:, None] == classes[None, :]).astype(float)
        if Ztr.shape[1] == 0:
            return float(np.mean(np.sum((Yva - Ytr.mean(0)) ** 2, axis=1)))
        mu, sd = Ztr.mean(0), Ztr.std(0) + 1e-9
        A = np.column_stack([np.ones(len(Ztr)), (Ztr - mu) / sd])
        lam = np.eye(A.shape[1])
        lam[0, 0] = 0
        B = np.linalg.solve(A.T @ A + lam, A.T @ Ytr)
        P = np.clip(np.column_stack([np.ones(len(Zva)), (Zva - mu) / sd]) @ B, 0, 1)
        return float(np.mean(np.sum((Yva - P) ** 2, axis=1)))

    return {"regression": ridge, "binary": logistic, "anomaly": logistic, "multiclass": multiclass_brier}[task]


def shared_quick_loss():
    """Search loss for a formula shared by several labels (columns of ``y``): the mean over labels of the
    binary search loss, each label with its own logistic regression on the shared statements."""
    binary = quick_loss("binary")

    def loss(Ztr, ytr, Zva, yva):
        return float(np.mean([binary(Ztr, ytr[:, j], Zva, yva[:, j]) for j in range(ytr.shape[1])]))

    return loss
