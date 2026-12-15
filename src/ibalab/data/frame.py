"""The common data structure every source returns."""

from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
import pandas as pd


@dataclass
class Frame:
    """A dataset ready for a study.

    Attributes:
        df: One row per observation; feature columns, target columns and helper columns.
            Rows are in time order for time series.
        features: Feature columns (numeric).
        targets: ``{task kind: default target column}``.
        groups: Expert feature groups ``{name: [columns]}``.
        embeddings: ``{name: (n_rows, d) array}`` aligned with ``df``; each is one group.
        time_series: Whether rows are ordered in time (enables walk-forward evaluation).
        blocks: Optional block id per row (an experiment, a day, a person); transformations never
            cross blocks and splits keep blocks whole.
        entities: Optional entity id per row in a panel (a stock, a sensor): transformations never
            cross entities, but unlike blocks they do not constrain the splits, which follow time.
        fixed_test: Optional ``{name: boolean mask}`` of source-defined test sets.
        label_span: How many rows after ``t`` a label already looks at (purge gap for splits).
        descriptions: Column -> plain-language description (shown in the app and given to the LLM).
        meta: Source description, licence, citation.
        units: ``{categorical column: its 0/1 indicator columns}`` ("smoker is yes"); see :func:`encode_categoricals`.
            Indicators stay crisp (0 or 1), get no cut points or typical values, and stay in one group.
        time_features: Whether time-based transformations (lags, rolling windows) are offered. False for records
            that are ordered in time for the splits but are not a series (sales of many stores by date).
    """

    df: pd.DataFrame
    features: list[str]
    targets: dict[str, str]
    groups: dict[str, list[str]]
    embeddings: dict[str, np.ndarray] = field(default_factory=dict)
    time_series: bool = True
    blocks: np.ndarray | None = None
    entities: np.ndarray | None = None
    fixed_test: dict[str, np.ndarray] = field(default_factory=dict)
    label_span: int = 0
    descriptions: dict[str, str] = field(default_factory=dict)
    meta: dict[str, str] = field(default_factory=dict)
    units: dict[str, list[str]] = field(default_factory=dict)
    time_features: bool = True

    def __len__(self) -> int:
        return len(self.df)

    def check(self) -> Frame:
        missing = [c for c in self.features if c not in self.df.columns]
        if missing:
            raise KeyError(f"feature columns missing from the data: {missing}")
        grouped = [c for cols in self.groups.values() for c in cols]
        unknown = [c for c in grouped if c not in self.features]
        if unknown:
            raise KeyError(f"group columns that are not features: {unknown}")
        if len(set(grouped)) != len(grouped):
            raise ValueError("a feature belongs to more than one group")
        stray = [c for cols in self.units.values() for c in cols if c not in self.features]
        if stray:
            raise KeyError(f"indicator columns that are not features: {stray}")
        for name, E in self.embeddings.items():
            if len(E) != len(self.df):
                raise ValueError(f"embedding {name} has {len(E)} rows, data has {len(self.df)}")
        return self

    def subset(self, rows: np.ndarray) -> Frame:
        """The same frame restricted to ``rows`` (integer positions, kept in order)."""
        rows = np.asarray(rows)
        return Frame(
            df=self.df.iloc[rows].reset_index(drop=True),
            features=self.features,
            targets=self.targets,
            groups=self.groups,
            embeddings={k: v[rows] for k, v in self.embeddings.items()},
            time_series=self.time_series,
            blocks=None if self.blocks is None else self.blocks[rows],
            entities=None if self.entities is None else self.entities[rows],
            fixed_test={k: v[rows] for k, v in self.fixed_test.items()},
            label_span=self.label_span,
            descriptions=self.descriptions,
            meta=self.meta,
            units=self.units,
            time_features=self.time_features,
        )

    def indicators(self) -> set[str]:
        """All 0/1 indicator columns of categorical variables."""
        return {c for cols in self.units.values() for c in cols}


OTHER = "other"


def _level_text(v) -> str:
    t = " ".join(str(v).split())
    return t[:40] if len(t) <= 40 else t[:37] + "..."


def encode_categoricals(
    df: pd.DataFrame, columns: list[str], top: int = 10
) -> tuple[pd.DataFrame, dict[str, list[str]], dict[str, str]]:
    """Each categorical column becomes 0/1 indicator columns named "<column> is <level>".

    The ``top`` most frequent levels (ties by name) get one indicator each and the rest share "<column> is other";
    a missing value is 0 in every indicator. A column with two levels and no missing value needs one indicator
    (the other level is its negation): the less frequent level is kept. Levels are counted on all rows, which uses
    no labels. Returns the data with the categorical columns replaced, ``{column: indicators}`` and descriptions.
    """
    out = df.drop(columns=columns)
    units: dict[str, list[str]] = {}
    desc: dict[str, str] = {}
    new: dict[str, np.ndarray] = {}
    for c in columns:
        s = df[c]
        miss = s.isna().to_numpy()
        txt = s.astype("string").fillna("").map(_level_text).to_numpy(dtype=object)
        counts = pd.Series(txt[~miss]).value_counts()
        if counts.empty:
            continue
        order = sorted(counts.index, key=lambda v: (-counts[v], v))
        keep = order[:top]
        if len(order) == 2 and not miss.any():
            keep = [sorted(order, key=lambda v: (counts[v], v))[0]]
        cols = []
        for lev in keep:
            name = f"{c} is {lev}"
            new[name] = ((txt == lev) & ~miss).astype(np.float64)
            desc[name] = f"{c} equals {lev!r} (1 if so, 0 if not)"
            cols.append(name)
        rest = [v for v in order if v not in keep]
        if rest and len(order) > 2:
            lev = OTHER if OTHER not in keep else f"({OTHER})"
            name = f"{c} is {lev}"
            new[name] = (np.isin(txt, rest) & ~miss).astype(np.float64)
            desc[name] = f"{c} takes one of its {len(rest)} rarer values (1 if so, 0 if not)"
            cols.append(name)
        units[c] = cols
    out = pd.concat([out, pd.DataFrame(new, index=df.index)], axis=1)
    return out, units, desc
