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
        )
