"""More statements than one conjunction per group (E27): growth on the residual, cross-group statements, and
statements read off a lasso path."""

import numpy as np
import pytest

from ibalab.config import StudyConfig
from ibalab.formula import PredicateSpace
from ibalab.pipeline import run_study
from ibalab.sparse import candidates


def cfg(kind, **iba):
    return StudyConfig.from_dict(
        {
            "name": "t",
            "data": {"source": "toy"},
            "task": {"kind": kind},
            "evaluation": {"n_splits": 3},
            "iba": {"seed": 0, **iba},
        }
    )


def test_candidates_cover_groups_and_pairs_across_groups():
    rng = np.random.default_rng(0)
    P = rng.uniform(0.01, 0.99, (400, 5))
    y = P[:, 0] * (1 - P[:, 3]) + 0.05 * rng.normal(size=400)
    space = PredicateSpace(P, list("abcde"), ["g1", "g2"], [[0, 1, 2], [3, 4]])
    rows = np.arange(400)
    within = candidates(space, rows, y, 2, "product", "identity", 1e-6, cross=0)
    assert {name for _, _, name in within} == {"g1", "g2"}
    assert max(len(c) for _, c, _ in within) == 2  # up to the literal limit
    cross = candidates(space, rows, y, 2, "product", "identity", 1e-6, cross=1)
    pairs = [(m, c) for m, c, name in cross if name == "g1 & g2"]
    assert pairs
    m, c = pairs[0]
    # the strongest pair across the groups is "a AND NOT d", the statement y was made of
    assert {(m[j], pos) for j, pos in c} == {(0, True), (3, False)}


def test_growth_keeps_the_formula_and_adds_statements(toy_frame):
    base = run_study(cfg("regression", max_literals=1), frame=toy_frame)
    grown = run_study(cfg("regression", max_literals=1, add_statements=3, cross_groups=2), frame=toy_frame)
    for b, g in zip(base.splits, grown.splits):
        for k, v in b.info["formula"].items():
            assert g.info["formula"][k] == v  # the chosen formula stays as it is
        assert len(g.info["formula"]) <= len(b.info["formula"]) + 3
    # one literal per group cannot say "a high AND b NOT high"; a cross-group or grown statement can
    added = [s.info["search"]["grown"]["added"] for s in grown.splits]
    assert any(added)
    assert grown.metrics["rmse"] < base.metrics["rmse"]


def test_growth_stops_when_nothing_helps(toy_frame):
    r = run_study(cfg("regression", max_literals=2, add_statements=3, add_min_gain=0.9), frame=toy_frame)
    assert all(not s.info["search"]["grown"]["added"] for s in r.splits)


@pytest.mark.parametrize("kind", ["regression", "binary"])
def test_sparse_selection_runs_and_respects_the_cap(toy_frame, kind):
    r = run_study(cfg(kind, max_literals=2, selection="sparse", sparse_choice="cap", max_statements=3), frame=toy_frame)
    assert np.isfinite(list(r.metrics.values())[0])
    assert all(len(s.info["feature_names"]) <= 3 for s in r.splits)


def test_sparse_options_are_validated():
    with pytest.raises(ValueError, match="max_statements"):
        cfg("binary", selection="sparse", sparse_choice="cap")
    with pytest.raises(ValueError, match="per_class"):
        cfg("multiclass", selection="sparse")
    assert cfg("binary", add_statements=2).fingerprint() != cfg("binary").fingerprint()


@pytest.mark.parametrize("kind", ["regression", "binary"])
def test_growth_with_thresholds_and_a_copula(toy_frame, kind):
    r = run_study(
        cfg(kind, max_literals=2, add_statements=2, cross_groups=1, thresholds="add", tnorm="gumbel"), frame=toy_frame
    )
    assert np.isfinite(list(r.metrics.values())[0])
    assert r.splits[0].info["_space"].gp is not None  # the copula travels with the grown statements
