"""Transformations of raw columns, computed causally (each row uses only its own and earlier rows,
never crossing a block), so they need no fitting and cannot leak the future.

A derived column is named ``<column>__<transform>`` and belongs to the same group as its column.
"""

from __future__ import annotations

import re

import numpy as np
import pandas as pd

from .config import TransformConfig


def _per_block(s: pd.Series, blocks: np.ndarray | None, fn) -> pd.Series:
    if blocks is None:
        return fn(s)
    return s.groupby(blocks, sort=False, group_keys=False).apply(fn)


def transform_column(s: pd.Series, recipe: list[str], cfg: TransformConfig, blocks, time_series: bool) -> pd.DataFrame:
    out: dict[str, pd.Series] = {}
    name = str(s.name)
    for t in recipe:
        if t == "raw":
            out[name] = s
        elif t == "log":
            out[f"{name}__log"] = np.log1p(s.clip(lower=0))
        elif not time_series:
            raise ValueError(f"transformation {t!r} needs time-ordered data; this dataset is not a time series")
        elif t == "zscore":
            for w in cfg.windows:

                def z(x, w=w):
                    mu = x.rolling(w, min_periods=max(2, w // 4)).mean()
                    sd = x.rolling(w, min_periods=max(2, w // 4)).std()
                    return (x - mu) / sd.replace(0, np.nan)

                out[f"{name}__z{w}"] = _per_block(s, blocks, z)
        elif t == "rolling_mean":
            for w in cfg.windows:
                out[f"{name}__mean{w}"] = _per_block(s, blocks, lambda x, w=w: x.rolling(w, min_periods=1).mean())
        elif t == "rolling_std":
            for w in cfg.windows:
                out[f"{name}__std{w}"] = _per_block(s, blocks, lambda x, w=w: x.rolling(w, min_periods=2).std())
        elif t == "diff":
            for lag in cfg.lags:
                out[f"{name}__diff{lag}"] = _per_block(s, blocks, lambda x, lag=lag: x - x.shift(lag))
        elif t == "lag":
            for lag in cfg.lags:
                out[f"{name}__lag{lag}"] = _per_block(s, blocks, lambda x, lag=lag: x.shift(lag))
        else:
            raise ValueError(f"unknown transformation {t!r}")
    return pd.DataFrame(out, index=s.index)


TAGS = {"z": "zscore", "mean": "rolling_mean", "std": "rolling_std", "diff": "diff", "lag": "lag", "log": "log"}
_DERIVED = re.compile(r"__(z|mean|std|diff|lag)\d+$|__log$")


def transform_of(column: str) -> str:
    """The transformation that made a design column (``raw`` for an untransformed one).

    Only the exact suffixes written by :func:`transform_column` count, so a raw column whose own name contains
    ``__`` (e.g. ``torso__acc__x_mean``) stays raw."""
    m = _DERIVED.search(column)
    if not m:
        return "raw"
    return TAGS[m.group(1) or "log"]


TIME_TRANSFORMS = {"zscore", "rolling_mean", "rolling_std", "diff", "lag"}


def build_design(
    df: pd.DataFrame,
    columns: list[str],
    cfg: TransformConfig,
    base_group: dict[str, str] | None,
    blocks: np.ndarray | None,
    time_series: bool,
) -> tuple[pd.DataFrame, dict[str, str]]:
    """Apply the recipes. Returns the design matrix and ``derived column -> base column``.

    ``base_group`` (column -> expert group) selects per-group recipes in ``cfg.per_group``.
    """
    parts, origin = [], {}
    for c in columns:
        g = (base_group or {}).get(c)
        recipe = cfg.per_group.get(g, cfg.default) if g else cfg.default
        d = transform_column(df[c].astype(float), recipe, cfg, blocks, time_series)
        parts.append(d)
        origin.update({k: c for k in d.columns})
    X = pd.concat(parts, axis=1) if parts else pd.DataFrame(index=df.index)
    return X.replace([np.inf, -np.inf], np.nan), origin
