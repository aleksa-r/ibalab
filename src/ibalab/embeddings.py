"""Turning an embedding (a learned vector per row) into a few IBA predicates with a meaning.

Treating every dimension of an embedding as a predicate and negating it as ``1 - x`` is
mathematically allowed after scaling, but "dimension 37 is high" means nothing and the product
of many such literals collapses towards 0. So an embedding group is first summarised into a
handful of graded statements, all fitted on training rows only:

``prototype``  cosine similarity to k prototypes (k-means centres of the training embeddings):
               "the sky looks like prototype 2"; its negation "does NOT look like prototype 2".
``class_prototype``  as ``prototype``, but k-means within each class of the training target, so each prototype is
               a typical case of one class ("looks like a typical malignant case 2"); k is split over the classes.
``probe``      a linear/logistic probe of the target on the embedding, its predictions on the
               training rows made by inner cross-validation (no optimism): "the image indicates
               a high value / class c".
``pca``        the leading principal components.
``raw``        every dimension, min-max scaled: the naive ``1 - x`` treatment, kept as an ablation.
``exclude``    the embedding is not used.
"""

from __future__ import annotations

import numpy as np

from .algebra import PredicateScaler
from .estimators import logistic_regression

PROBE_C = (0.001, 0.01, 0.1, 1.0, 10.0)
PROBE_ALPHAS = tuple(10.0**k for k in range(-1, 7))
_TUNED: dict[str, tuple] = {}  # a tuned probe is the same for every IBA setting on the same training rows


class EmbeddingPredicates:
    def __init__(
        self,
        mode: str = "prototype",
        n_components: int = 4,
        task: str = "regression",
        seed: int = 0,
        probe: str = "fixed",
        blocks: np.ndarray | None = None,
        time_series: bool = False,
    ):
        """``blocks`` (of the training rows) and ``time_series`` only matter for a tuned probe's inner folds."""
        self.mode, self.k, self.task, self.seed = mode, n_components, task, seed
        self.probe, self.blocks, self.time_series = probe, blocks, time_series

    def _probe_folds(self, n: int, y) -> list[tuple[np.ndarray, np.ndarray]]:
        """Three folds that cover every training row: whole blocks, stretches of time, or shuffled rows."""
        from sklearn.model_selection import KFold

        from .evaluation import grouped, stratified

        rows = np.arange(n)
        if self.blocks is not None and len(np.unique(self.blocks)) >= 2:
            return list(grouped(rows, np.asarray(self.blocks), 3))
        if self.time_series:
            return list(KFold(3).split(rows))
        return list(stratified(rows, None if self.task == "regression" else y, 3, seed=self.seed))

    def _tune_probe(self, E: np.ndarray, y) -> tuple[object, np.ndarray]:
        """The probe with the regularisation that does best on the inner folds, refitted on all training rows, and
        its predictions on the training rows, each made by a probe that did not see the row's fold."""
        import hashlib

        from sklearn.linear_model import Ridge
        from sklearn.pipeline import make_pipeline
        from sklearn.preprocessing import StandardScaler

        y = np.asarray(y)
        folds = self._probe_folds(len(E), y)
        h = hashlib.blake2b(repr((self.task, E.shape, y.dtype.str)).encode())
        h.update(E.tobytes())
        h.update(repr(y.tolist()).encode())
        for _, te in folds:
            h.update(np.asarray(te, np.int64).tobytes())
        key = h.hexdigest()
        if key in _TUNED:
            return _TUNED[key]
        clf = self.task != "regression"
        classes = np.unique(y) if clf else None

        def model(s):
            top = logistic_regression(C=s, max_iter=2000) if clf else Ridge(alpha=s)
            return make_pipeline(StandardScaler(), top)

        best = None
        for s in PROBE_C if clf else PROBE_ALPHAS:
            out = np.zeros((len(E), len(classes))) if clf else np.zeros(len(E))
            for tr, te in folds:
                m = model(s).fit(E[tr], y[tr])
                if clf:  # a class can be missing from a fold of whole blocks
                    out[np.ix_(te, np.searchsorted(classes, m.classes_))] = m.predict_proba(E[te])
                else:
                    out[te] = m.predict(E[te])
            if clf:
                loss = -np.log(np.clip(out[np.arange(len(y)), np.searchsorted(classes, y)], 1e-6, 1)).mean()
            else:
                loss = ((out - y) ** 2).mean()
            if best is None or loss < best[0]:
                best = (loss, s, out)
        fitted = model(best[1]).fit(E, y)
        fitted.strength_ = best[1]
        while len(_TUNED) >= 8:
            _TUNED.pop(next(iter(_TUNED)))
        _TUNED[key] = (fitted, best[2])
        return _TUNED[key]

    def _probe_model(self):
        from sklearn.linear_model import RidgeCV
        from sklearn.pipeline import make_pipeline
        from sklearn.preprocessing import StandardScaler

        if self.task == "regression":
            return make_pipeline(StandardScaler(), RidgeCV(alphas=np.logspace(-2, 4, 13)))
        return make_pipeline(StandardScaler(), logistic_regression(C=0.5, max_iter=2000))

    def _raw_scores(self, E: np.ndarray, fitting: bool, y=None) -> np.ndarray:
        if self.mode in ("prototype", "class_prototype"):
            En = E / (np.linalg.norm(E, axis=1, keepdims=True) + 1e-12)
            return En @ self.centres_.T
        if self.mode == "pca":
            return self.pca_.transform((E - self.mu_) / self.sd_)
        if self.mode == "raw":
            return E
        if self.mode == "probe":
            if fitting and self.probe == "tuned":
                out = self.tuned_oof_
            elif fitting:
                from sklearn.model_selection import KFold, StratifiedKFold, cross_val_predict

                cv = (
                    KFold(3, shuffle=True, random_state=self.seed)
                    if self.task == "regression"
                    else StratifiedKFold(3, shuffle=True, random_state=self.seed)
                )
                method = "predict" if self.task == "regression" else "predict_proba"
                out = cross_val_predict(self._probe_model(), E, y, cv=cv, method=method)
            else:
                out = self.probe_.predict(E) if self.task == "regression" else self.probe_.predict_proba(E)
            out = np.atleast_2d(out.T).T if out.ndim == 1 else out
            return out[:, 1:2] if out.shape[1] == 2 else out
        raise ValueError(f"unknown embedding mode {self.mode!r}")

    def fit(self, E: np.ndarray, y=None) -> EmbeddingPredicates:
        E = np.asarray(E, np.float64)
        if self.mode == "prototype":
            from sklearn.cluster import KMeans

            En = E / (np.linalg.norm(E, axis=1, keepdims=True) + 1e-12)
            km = KMeans(self.k, n_init=5, random_state=self.seed).fit(En[:20000])
            self.centres_ = km.cluster_centers_ / (np.linalg.norm(km.cluster_centers_, axis=1, keepdims=True) + 1e-12)
        elif self.mode == "class_prototype":
            from sklearn.cluster import KMeans

            if y is None or self.task == "regression":
                raise ValueError("class prototypes need a class target")
            En = E / (np.linalg.norm(E, axis=1, keepdims=True) + 1e-12)
            y = np.asarray(y)
            classes = list(np.unique(y))
            per = max(1, self.k // len(classes))
            centres, labels = [], []
            for c in classes:
                Ec = En[y == c][:20000]
                kc = min(per, len(Ec))
                km = KMeans(kc, n_init=5, random_state=self.seed).fit(Ec)
                centres.append(km.cluster_centers_)
                labels += [f"{c}_{i + 1}" for i in range(kc)]
            C = np.vstack(centres)
            self.centres_ = C / (np.linalg.norm(C, axis=1, keepdims=True) + 1e-12)
            self.centre_labels_ = labels
        elif self.mode == "pca":
            from sklearn.decomposition import PCA

            self.mu_, self.sd_ = E.mean(0), E.std(0) + 1e-9
            self.pca_ = PCA(min(self.k, E.shape[1]), random_state=self.seed).fit((E - self.mu_) / self.sd_)
        elif self.mode == "probe":
            if y is None:
                raise ValueError("the probe needs the training target")
            if self.probe == "tuned":
                self.probe_, self.tuned_oof_ = self._tune_probe(E, y)
            else:
                self.probe_ = self._probe_model().fit(E, y)
        S = self._raw_scores(E, fitting=True, y=y)
        self._train_scores = S
        self.scaler_ = PredicateScaler("minmax" if self.mode == "raw" else "rank").fit(S)
        self.names_ = self._names(S.shape[1], y)
        return self

    def _names(self, m: int, y) -> list[str]:
        if self.mode == "prototype":
            return [f"like_prototype_{i + 1}" for i in range(m)]
        if self.mode == "class_prototype":
            return [f"like_{lab}" for lab in self.centre_labels_]
        if self.mode == "pca":
            return [f"component_{i + 1}" for i in range(m)]
        if self.mode == "raw":
            return [f"dim_{i}" for i in range(m)]
        if self.task == "regression" or m == 1:
            return ["probe_high"]
        classes = self.probe_.classes_
        return [f"probe_{c}" for c in classes]

    def transform(self, E: np.ndarray) -> np.ndarray:
        return self.scaler_.transform(self._raw_scores(np.asarray(E, np.float64), fitting=False))

    def fit_transform(self, E: np.ndarray, y=None) -> np.ndarray:
        """Training-row predicates (for ``probe``: out-of-fold predictions)."""
        self.fit(E, y)
        return self.scaler_.transform(self._train_scores)
