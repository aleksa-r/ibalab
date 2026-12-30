"""Splits that never leak, metrics per task, and paired statistical comparisons.

Splitting rules:

* **Confirmation hold-out** (kept aside during development): the last ``test_fraction`` of a
  time series, the last blocks (experiments, days) of a blocked dataset, a stratified random
  ``test_fraction`` of a plain table - unless the source defines its own test sets.
* **Development splits** inside the rest: expanding-window walk-forward for time series, with
  ``purge`` rows dropped between training and test (the label's look-ahead); grouped folds
  for blocked data (a block is never split); stratified K-fold (repeatable) for plain tables.
* **Inner folds** (formula search) follow the same rules inside the training rows.
"""

from __future__ import annotations

from collections.abc import Iterator

import numpy as np

Split = tuple[np.ndarray, np.ndarray]


def holdout_mask(n: int, time_series: bool, blocks: np.ndarray | None, y, fraction: float, seed: int = 0) -> np.ndarray:
    """Boolean mask of confirmation rows."""
    test = np.zeros(n, bool)
    if blocks is not None:
        uniq = list(dict.fromkeys(blocks.tolist()))  # order of appearance
        k = max(1, int(round(fraction * len(uniq))))
        test[np.isin(blocks, uniq[-k:])] = True
    elif time_series:
        test[int(n * (1 - fraction)) :] = True
    else:
        from sklearn.model_selection import train_test_split

        idx = np.arange(n)
        strat = y if y is not None and len(np.unique(y)) < max(50, n // 20) else None
        _, te = train_test_split(idx, test_size=fraction, random_state=seed, stratify=strat)
        test[te] = True
    return test


def walk_forward(rows: np.ndarray, n_splits: int, purge: int, min_train_fraction: float = 0.3) -> Iterator[Split]:
    """Expanding window: the last (1 - min_train_fraction) of ``rows`` is cut into ``n_splits``
    test chunks; each trains on everything before its chunk minus ``purge`` rows."""
    n = len(rows)
    start = int(n * min_train_fraction)
    edges = np.linspace(start, n, n_splits + 1).astype(int)
    for a, b in zip(edges[:-1], edges[1:], strict=True):
        tr_end = max(0, a - purge)
        if tr_end < 10 or b <= a:
            continue
        yield rows[:tr_end], rows[a:b]


def grouped(rows: np.ndarray, blocks: np.ndarray, n_splits: int) -> Iterator[Split]:
    uniq = np.array(list(dict.fromkeys(blocks[rows].tolist())))
    for chunk in np.array_split(uniq, min(n_splits, len(uniq))):
        te_mask = np.isin(blocks[rows], chunk)
        yield rows[~te_mask], rows[te_mask]


def stratified(rows: np.ndarray, y, n_splits: int, repeats: int = 1, seed: int = 0) -> Iterator[Split]:
    from sklearn.model_selection import KFold, StratifiedKFold

    for r in range(repeats):
        yy = None if y is None else np.asarray(y)[rows]
        if yy is not None and len(np.unique(yy)) <= max(50, len(rows) // 20):
            cv = StratifiedKFold(n_splits, shuffle=True, random_state=seed + r)
            it = cv.split(rows, yy)
        else:
            it = KFold(n_splits, shuffle=True, random_state=seed + r).split(rows)
        for tr, te in it:
            yield rows[tr], rows[te]


def splits(
    rows: np.ndarray, *, time_series: bool, blocks, y, n_splits: int, purge: int, repeats: int = 1, seed: int = 0
) -> list[Split]:
    if blocks is not None:
        return list(grouped(rows, blocks, n_splits))
    if time_series:
        return list(walk_forward(rows, n_splits, purge))
    return list(stratified(rows, y, n_splits, repeats, seed))


def inner_folds(n: int, *, time_series: bool, blocks, y, n_splits: int, purge: int, seed: int = 0) -> list[Split]:
    """Folds over positions 0..n-1 of a training set (for the formula search)."""
    rows = np.arange(n)
    if blocks is not None and len(np.unique(blocks)) >= 2:  # a block is never split, even with few blocks
        return list(grouped(rows, blocks, min(n_splits, len(np.unique(blocks)))))
    if time_series:
        return list(walk_forward(rows, n_splits, purge, min_train_fraction=0.4))
    return list(stratified(rows, y, n_splits, 1, seed))


# ----------------------------------------------------------------------------- metrics
def pointwise_loss(task: str, y, pred, classes=None) -> np.ndarray:
    """Loss per row: squared error (regression), log loss (binary, anomaly, multiclass)."""
    eps = 1e-12
    if task == "regression":
        return (np.asarray(y, float) - pred) ** 2
    if task == "multiclass":
        col = {c: i for i, c in enumerate(classes)}
        p = np.array([pred[i, col[c]] if c in col else eps for i, c in enumerate(y)], dtype=np.float64)
        return -np.log(np.clip(p, eps, 1))
    # float64 first: in float32 (XGBoost's output) 1 - 1e-12 rounds to 1, and 0 * log(0) would give NaN
    p = np.clip(np.asarray(pred, dtype=np.float64), eps, 1 - eps)
    y = np.asarray(y, float)
    return -(y * np.log(p) + (1 - y) * np.log(1 - p))


def metrics(task: str, y, pred, classes=None, naive=None) -> dict[str, float]:
    from sklearn import metrics as M

    out: dict[str, float] = {}
    if task == "regression":
        y = np.asarray(y, float)
        out["rmse"] = float(np.sqrt(np.mean((y - pred) ** 2)))
        out["mae"] = float(np.mean(np.abs(y - pred)))
        out["r2"] = float(1 - np.sum((y - pred) ** 2) / np.sum((y - y.mean()) ** 2))
        if naive is not None:
            rn = float(np.sqrt(np.mean((y - naive) ** 2)))
            out["rmse_naive"] = rn
            out["skill"] = 1 - out["rmse"] / rn
        return out
    if task == "multiclass":
        labels = np.asarray(classes)[np.argmax(pred, axis=1)]
        out["log_loss"] = float(np.mean(pointwise_loss(task, y, pred, classes)))
        out["accuracy"] = float(M.accuracy_score(y, labels))
        out["balanced_accuracy"] = float(M.balanced_accuracy_score(y, labels))
        out["macro_f1"] = float(M.f1_score(y, labels, average="macro"))
        return out
    y = np.asarray(y, float)
    out["log_loss"] = float(np.mean(pointwise_loss(task, y, pred)))
    out["brier"] = float(np.mean((y - pred) ** 2))
    if 0 < y.mean() < 1:
        out["roc_auc"] = float(M.roc_auc_score(y, pred))
        out["pr_auc"] = float(M.average_precision_score(y, pred))
    out["f1"] = float(M.f1_score(y, pred >= 0.5)) if y.sum() else float("nan")
    out["accuracy"] = float(np.mean(y == (pred >= 0.5)))
    out["mcc"] = float(M.matthews_corrcoef(y, pred >= 0.5))
    out["base_rate"] = float(y.mean())
    return out


def poisson_deviance(y, pred) -> float:
    """Mean Poisson deviance of predicted counts (raised to at least 1e-6: a count model never predicts below 0)."""
    from scipy.special import xlogy

    y, mu = np.asarray(y, float), np.maximum(np.asarray(pred, float), 1e-6)
    return float(np.mean(2 * (xlogy(y, y / mu) - y + mu)))


def weighted_kappa(y, pred) -> float:
    """Quadratic weighted kappa of ordered grades, the predicted value rounded to the nearest grade in range."""
    from sklearn.metrics import cohen_kappa_score

    y = np.asarray(y, float).round().astype(int)
    grade = np.clip(np.rint(np.asarray(pred, float)), y.min(), y.max()).astype(int)
    return float(cohen_kappa_score(y, grade, weights="quadratic"))


def concordance(y, pred) -> float:
    """Share of row pairs with different targets that the prediction puts in the right order (a tie counts half).
    Rows at a cap are tied with one another, so for a time capped at a horizon this is the concordance index with
    the rows beyond the horizon censored there."""
    y, pred = np.asarray(y, float), np.asarray(pred, float)
    right, pairs = 0.0, 0
    for v in np.unique(y)[:-1]:
        later = np.sort(pred[y > v])
        p = pred[y == v]
        lo, hi = np.searchsorted(later, p, "left"), np.searchsorted(later, p, "right")
        right += float(np.sum(len(later) - hi) + 0.5 * np.sum(hi - lo))
        pairs += len(later) * len(p)
    return right / pairs if pairs else float("nan")


def extra_metrics(names, y, pred) -> dict[str, float]:
    """The metrics named in ``evaluation.extra_metrics``, for a numeric target."""
    fns = {"poisson_deviance": poisson_deviance, "weighted_kappa": weighted_kappa, "concordance": concordance}
    return {n: fns[n](y, pred) for n in names}


def multilabel_metrics(Y, P) -> dict[str, float]:
    """Y, P: (rows, labels) 0/1 truth and probabilities. Log loss and Brier are means over labels."""
    from sklearn import metrics as M

    Y, P = np.asarray(Y, float), np.asarray(P, float)
    eps = 1e-12
    Pc = np.clip(P, eps, 1 - eps)
    hard = P >= 0.5
    auc = [M.roc_auc_score(Y[:, j], P[:, j]) for j in range(Y.shape[1]) if 0 < Y[:, j].mean() < 1]
    return {
        "log_loss": float(np.mean(-(Y * np.log(Pc) + (1 - Y) * np.log(1 - Pc)))),
        "brier": float(np.mean((Y - P) ** 2)),
        "macro_roc_auc": float(np.mean(auc)) if auc else float("nan"),
        "hamming_loss": float(np.mean(hard != Y)),
        "micro_f1": float(M.f1_score(Y, hard, average="micro", zero_division=0)),
        "macro_f1": float(M.f1_score(Y, hard, average="macro", zero_division=0)),
        "subset_accuracy": float(np.mean(np.all(hard == Y, axis=1))),
    }


PRIMARY = {
    "regression": "rmse",
    "binary": "log_loss",
    "anomaly": "pr_auc",
    "multiclass": "log_loss",
    "multilabel": "log_loss",
}
HIGHER_IS_BETTER = {
    "pr_auc",
    "roc_auc",
    "accuracy",
    "balanced_accuracy",
    "macro_f1",
    "f1",
    "skill",
    "r2",
    "macro_roc_auc",
    "micro_f1",
    "subset_accuracy",
    "weighted_kappa",
    "concordance",
}


# ----------------------------------------------------------------------------- paired comparison
def block_bootstrap_ci(d: np.ndarray, block: int, n_boot: int = 2000, seed: int = 0, alpha: float = 0.05):
    """Moving-block bootstrap CI of the mean of a (time-ordered) loss difference."""
    d = np.asarray(d, float)
    n = len(d)
    block = max(1, min(block, n))
    rng = np.random.default_rng(seed)
    n_blocks = int(np.ceil(n / block))
    starts = rng.integers(0, n - block + 1, size=(n_boot, n_blocks))
    idx = (starts[:, :, None] + np.arange(block)).reshape(n_boot, -1)[:, :n]
    means = d[idx].mean(axis=1)
    return float(np.quantile(means, alpha / 2)), float(np.quantile(means, 1 - alpha / 2))


def diebold_mariano(d: np.ndarray, lag: int) -> dict[str, float]:
    """DM test of equal expected loss (HAC variance with Bartlett weights up to ``lag``)."""
    from scipy.stats import norm

    d = np.asarray(d, float)
    n = len(d)
    dc = d - d.mean()
    v = np.dot(dc, dc) / n
    for k in range(1, min(lag, n - 1) + 1):
        v += 2 * (1 - k / (lag + 1)) * np.dot(dc[k:], dc[:-k]) / n
    stat = d.mean() / np.sqrt(max(v, 1e-300) / n)
    return {"dm_stat": float(stat), "p_value": float(2 * norm.sf(abs(stat)))}


def corrected_t(fold_diffs: np.ndarray, test_fraction: float) -> dict[str, float]:
    """Nadeau-Bengio corrected resampled t-test over CV-fold differences."""
    from scipy.stats import t

    d = np.asarray(fold_diffs, float)
    k = len(d)
    if k < 2:
        return {"t_stat": float("nan"), "p_value": float("nan")}
    var = d.var(ddof=1) * (1 / k + test_fraction / (1 - test_fraction))
    stat = d.mean() / np.sqrt(max(var, 1e-300))
    return {"t_stat": float(stat), "p_value": float(2 * t.sf(abs(stat), k - 1))}
