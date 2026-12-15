"""Automatic feature groups: cluster the columns by how strongly they move together.

All methods work on the (Spearman) correlation matrix of the *training rows*:

==============  ==========================================  =====================================
method          what is clustered                           automatic number of groups
==============  ==========================================  =====================================
hierarchical    distance 1 - |rho|, average linkage         best silhouette over ``k_range``
spectral        affinity |rho|                              largest eigengap of the Laplacian
kmeans          each column's row of |rho| as a point       best silhouette over ``k_range``
varclus         split a group while its 2nd eigenvalue > 1  Kaiser rule (built in)
==============  ==========================================  =====================================

Groups larger than ``max_group_size`` are split again (hierarchically), since a formula only
uses a few literals per group and large groups make the search space explode. Each group is
named after its most central column (highest mean |rho| with the rest of the group).
"""

from __future__ import annotations

import numpy as np
import pandas as pd


def correlation(X: pd.DataFrame, max_rows: int = 20000, seed: int = 0) -> np.ndarray:
    if len(X) > max_rows:
        X = X.sample(max_rows, random_state=seed)
    R = X.rank().corr().to_numpy()
    return np.nan_to_num(R, nan=0.0)


def _silhouette_k(D: np.ndarray, labels_for_k, k_range, stable: bool = False) -> tuple[int, np.ndarray]:
    from sklearn.metrics import silhouette_score

    best = (-np.inf, None, None)
    for k in range(k_range[0], k_range[1] + 1):
        if k >= len(D):
            break
        labels = labels_for_k(k)
        if len(np.unique(labels)) < 2:
            continue
        s = silhouette_score(D, labels, metric="precomputed")
        if stable:  # library versions differ in the last bits: a near-tie goes to the smaller k everywhere
            s = round(float(s), 6)
        if s > best[0]:
            best = (s, k, labels)
    if best[1] is None:
        return 1, np.zeros(len(D), int)
    return best[1], best[2]


def _hierarchical(A: np.ndarray, k, k_range, stable: bool = False):
    from scipy.cluster.hierarchy import fcluster, linkage
    from scipy.spatial.distance import squareform

    D = 1 - A
    np.fill_diagonal(D, 0)
    Z = linkage(squareform(D, checks=False), method="average")

    def cut(kk):
        return fcluster(Z, t=kk, criterion="maxclust") - 1

    if k == "auto":
        return _silhouette_k(D, cut, k_range, stable)[1]
    return cut(int(k))


def _kmeans(A: np.ndarray, k, k_range, seed):
    from sklearn.cluster import KMeans

    D = 1 - A
    np.fill_diagonal(D, 0)

    def cut(kk):
        return KMeans(kk, n_init=10, random_state=seed).fit_predict(A)

    if k == "auto":
        return _silhouette_k(D, cut, k_range)[1]
    return cut(int(k))


def eigengap_k(A: np.ndarray, k_range) -> int:
    """Number of clusters from the largest gap in the spectrum of the normalised Laplacian."""
    d = A.sum(axis=1)
    Dm = np.diag(1 / np.sqrt(np.maximum(d, 1e-12)))
    L = np.eye(len(A)) - Dm @ A @ Dm
    ev = np.sort(np.linalg.eigvalsh(L))
    lo, hi = max(1, k_range[0]), min(k_range[1], len(A) - 1)
    gaps = [(ev[k] - ev[k - 1], k) for k in range(lo, hi + 1)]
    return max(gaps)[1] if gaps else 1


def _spectral(A: np.ndarray, k, k_range, seed):
    from sklearn.cluster import SpectralClustering

    kk = eigengap_k(A, k_range) if k == "auto" else int(k)
    if kk <= 1:
        return np.zeros(len(A), int)
    return SpectralClustering(kk, affinity="precomputed", random_state=seed, assign_labels="cluster_qr").fit_predict(A)


def _varclus(R: np.ndarray, k, k_range):
    """Divisive variable clustering in the spirit of SAS VARCLUS."""
    clusters = [list(range(len(R)))]
    k_max = k_range[1] if k == "auto" else int(k)
    while len(clusters) < k_max:
        best = None
        for i, c in enumerate(clusters):
            if len(c) < 2:
                continue
            ev, vec = np.linalg.eigh(R[np.ix_(c, c)])
            if k == "auto" and ev[-2] <= 1.0:
                continue
            if best is None or ev[-2] > best[0]:
                best = (ev[-2], i, vec[:, -1], vec[:, -2])
        if best is None:
            break
        _, i, v1, v2 = best
        c = clusters.pop(i)
        a = [col for col, x, y in zip(c, v1, v2, strict=True) if abs(x) >= abs(y)]
        b = [col for col in c if col not in a]
        if not a or not b:
            clusters.append(c)
            break
        clusters += [a, b]
    labels = np.zeros(len(R), int)
    for g, c in enumerate(clusters):
        labels[c] = g
    return labels


def _split_large(groups: list[list[int]], A: np.ndarray, max_size: int) -> list[list[int]]:
    out = []
    for g in groups:
        if len(g) <= max_size:
            out.append(g)
            continue
        sub = A[np.ix_(g, g)]
        labels = _hierarchical(sub, 2, (2, 2))
        parts = [[g[i] for i in np.flatnonzero(labels == lab)] for lab in np.unique(labels)]
        if len(parts) < 2:  # cannot split by correlation: cut in halves
            parts = [g[: len(g) // 2], g[len(g) // 2 :]]
        out += _split_large(parts, A, max_size)
    return out


def auto_groups(
    X: pd.DataFrame,
    method: str = "hierarchical",
    k: int | str = "auto",
    k_range=(2, 12),
    max_group_size: int = 8,
    seed: int = 0,
    stable: bool = False,
) -> dict[str, list[str]]:
    """Cluster the columns of ``X`` (training rows only) into named groups. ``stable`` rounds the correlations to
    9 decimals and the silhouette to 6, so near-ties resolve the same way with any library version."""
    cols = list(X.columns)
    if len(cols) == 1:
        return {cols[0]: cols}
    R = correlation(X, seed=seed)
    A = np.abs(R)
    if stable:
        A = np.round(A, 9)
    np.fill_diagonal(A, 1.0)
    if method == "hierarchical":
        labels = _hierarchical(A, k, k_range, stable)
    elif method == "kmeans":
        labels = _kmeans(A, k, k_range, seed)
    elif method == "spectral":
        labels = _spectral(A, k, k_range, seed)
    elif method == "varclus":
        labels = _varclus(R, k, k_range)
    else:
        raise ValueError(f"unknown clustering method {method!r}")
    groups = [list(np.flatnonzero(labels == lab)) for lab in np.unique(labels)]
    groups = _split_large(groups, A, max_group_size)
    named: dict[str, list[str]] = {}
    for g in sorted(groups, key=lambda g: (-len(g), g[0])):
        centre = g[int(np.argmax(A[np.ix_(g, g)].mean(axis=1)))]
        name = f"around_{cols[centre]}"
        while name in named:
            name += "_"
        named[name] = [cols[i] for i in g]
    return named
