"""Categorical attributes "x is c", kept crisp, counted once and kept in one group; grouped splits by patient."""

import numpy as np
import pandas as pd

from ibalab.algebra import PredicateScaler
from ibalab.config import StudyConfig
from ibalab.data import Frame, encode_categoricals
from ibalab.evaluation import holdout_mask, splits
from ibalab.formula import _literal_text
from ibalab.pipeline import keep_units, run_study


def test_encoding_top_levels_other_and_two_levels():
    df = pd.DataFrame(
        {
            "colour": list("abcdefghijklm") * 4 + [None],
            "smoker": ["yes"] * 10 + ["no"] * 43,
            "n": np.arange(53.0),
        }
    )
    out, units, desc = encode_categoricals(df, ["colour", "smoker"], top=10)
    assert units["smoker"] == ["smoker is yes"]  # two levels, no missing value: one indicator, the rarer level
    assert len(units["colour"]) == 11 and units["colour"][-1] == "colour is other"
    assert out.loc[52, units["colour"]].sum() == 0  # a missing value is 0 in every indicator
    assert out[units["colour"]].iloc[:52].sum(axis=1).eq(1).all()
    assert "n" in out.columns and "colour" not in out.columns and set(desc) == set(sum(units.values(), []))


def test_literal_text_and_crisp_scaling():
    assert _literal_text("smoker is yes", True) == "smoker is yes"
    assert _literal_text("smoker is yes", False) == "smoker is NOT yes"
    assert _literal_text("smoker is yes__lag1", False) == "smoker is NOT yes__lag1"
    assert _literal_text("x", False) == "x NOT high"
    X = np.array([[0.0, 1.0], [1.0, 2.0], [0.0, 3.0], [0.0, 4.0]])
    Z = PredicateScaler("rank", crisp=[True, False]).fit_transform(X)
    assert np.allclose(Z[:, 0], [0.01, 0.99, 0.01, 0.01])  # an indicator stays 0/1, not its rank
    assert len(np.unique(Z[:, 1])) == 4


def test_keep_units_moves_levels_to_one_group():
    groups = {"g1": ["a", "c is x", "c is y"], "g2": ["b", "c is z"]}
    out = keep_units(groups, {"c": ["c is x", "c is y", "c is z"]})
    assert out == {"g1": ["a", "c is x", "c is y", "c is z"], "g2": ["b"]}


def _cat_frame(n=600, seed=0):
    rng = np.random.default_rng(seed)
    df = pd.DataFrame(
        {
            "colour": rng.choice(["red", "green", "blue"], n),
            "a": rng.normal(size=n),
            "b": rng.normal(size=n),
            "patient": np.repeat(np.arange(n // 6), 6),
        }
    )
    df["y"] = ((df["colour"] == "red") & (df["a"] > 0)).astype(float) + 0.1 * rng.normal(size=n)
    df["y_bin"] = (df["y"] > 0.5).astype(float)
    enc, units, desc = encode_categoricals(df, ["colour"])
    feats = ["a", "b"] + units["colour"]
    return Frame(
        df=enc,
        features=feats,
        targets={"regression": "y", "binary": "y_bin"},
        groups={"a": ["a"], "b": ["b"], "colour": units["colour"]},
        time_series=False,
        blocks=enc["patient"].to_numpy(),
        descriptions=desc,
        units=units,
    )


def test_study_with_categorical_attributes():
    fr = _cat_frame()
    cfg = StudyConfig.from_dict(
        {
            "name": "t",
            "data": {"source": "toy"},
            "task": {"kind": "binary"},
            "groups": {"mode": "auto"},
            "evaluation": {"n_splits": 3},
            "iba": {"seed": 0, "thresholds": "add", "about": True, "max_literals": "sqrt"},
        }
    )
    r = run_study(cfg, frame=fr)
    space = r.splits[0].info["_space"]
    lev = [n for n in space.names if n.startswith("colour is ")]
    assert lev and not [n for n in space.names if n.startswith("colour is ") and (" above " in n or " about " in n)]
    in_one = [g for g, m in zip(space.groups, space.members, strict=True) if any(space.names[i] in lev for i in m)]
    assert len(in_one) == 1  # the levels of one categorical sit in one group
    i = space.names.index(lev[0])
    assert set(np.round(np.unique(space.P[:, i]), 6)) <= {0.01, 0.99}
    assert np.isfinite(r.metrics["log_loss"])


def test_grouped_splits_keep_patients_whole():
    fr = _cat_frame()
    test = holdout_mask(len(fr), False, fr.blocks, None, 0.15)
    assert not set(fr.blocks[test]) & set(fr.blocks[~test])
    for tr, te in splits(np.flatnonzero(~test), time_series=False, blocks=fr.blocks, y=None, n_splits=4, purge=0):
        assert not set(fr.blocks[tr]) & set(fr.blocks[te])


def test_csv_source_categorical(tmp_path):
    from ibalab.data.sources import csv

    fr = _cat_frame()
    raw = pd.DataFrame(
        {"colour": np.where(fr.df["colour is red"] == 1, "red", "other"), "a": fr.df["a"], "y": fr.df["y"]}
    )
    p = tmp_path / "d.csv"
    raw.to_csv(p, index=False)
    plain = csv(path=str(p), target="y")
    assert plain.features == ["a"] and not plain.units  # text columns are left out unless asked for
    cat = csv(path=str(p), target="y", categorical="auto")
    assert cat.units == {"colour": ["colour is red"]} or cat.units == {"colour": ["colour is other"]}
    assert set(cat.features) == {"a"} | set(cat.units["colour"])


def test_cross_pairs_scored_in_blocks_match():
    from ibalab import sparse
    from ibalab.formula import PredicateSpace

    rng = np.random.default_rng(3)
    P = rng.uniform(0.01, 0.99, size=(300, 12))
    y = (P[:, 0] * P[:, 5] + 0.1 * rng.normal(size=300) > 0.3).astype(float)
    space = PredicateSpace(
        P, [f"x{i}" for i in range(12)], [f"g{i}" for i in range(6)], [[2 * i, 2 * i + 1] for i in range(6)]
    )
    rows = np.arange(300)
    whole = sparse.candidates(space, rows, y, 2, "product", "identity", 1e-6, 2)
    old = sparse.CHUNK_CELLS
    try:
        sparse.CHUNK_CELLS = 300 * 7  # seven pairs a block
        blocks = sparse.candidates(space, rows, y, 2, "product", "identity", 1e-6, 2)
    finally:
        sparse.CHUNK_CELLS = old
    assert [(m, c, n) for m, c, n in whole] == [(m, c, n) for m, c, n in blocks]
