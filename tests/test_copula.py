"""The generalized product fitted to the training rows (E28): the empirical copula and a Gumbel copula."""

import numpy as np
import pytest

from ibalab.algebra import CopulaProduct, conjunction
from ibalab.config import StudyConfig
from ibalab.pipeline import run_study


@pytest.fixture
def data():
    rng = np.random.default_rng(0)
    n = 4000
    indep = rng.uniform(0.01, 0.99, (n, 3))
    x = rng.uniform(0.01, 0.99, n)
    same = np.column_stack([x, x, rng.uniform(0.01, 0.99, n)])
    return indep, same, rng.uniform(0.01, 0.99, (500, 3))


@pytest.mark.parametrize("kind", ["copula", "gumbel"])
def test_copula_between_product_and_minimum(data, kind):
    indep, same, t = data
    gi, gs = CopulaProduct(indep, kind), CopulaProduct(same, kind)
    # independent attributes: the product; one attribute measured twice: the minimum
    assert np.abs(gi.conjunction(t, [0, 1], []) - t[:, 0] * t[:, 1]).max() < 0.02
    tt = t.copy()
    tt[:, 1] = tt[:, 0]
    assert np.abs(gs.conjunction(tt, [0, 1], []) - tt[:, 0]).max() < 0.02
    # a statement of one attribute is the attribute; negations by inclusion-exclusion stay in [0, 1]
    assert np.allclose(gi.conjunction(t, [2], []), t[:, 2])
    assert np.allclose(gi.conjunction(t, [], [2]), 1 - t[:, 2])
    v = gi.conjunction(t, [0], [1, 2])
    assert v.min() >= 0 and v.max() <= 1
    assert np.abs(v - t[:, 0] * (1 - t[:, 1]) * (1 - t[:, 2])).max() < 0.02
    assert np.allclose(conjunction(t, [0, 1], [], "copula", gi), gi.conjunction(t, [0, 1], []))


def test_copula_reads_as_shares_of_training_rows(data):
    indep, _, _ = data
    g = CopulaProduct(indep, "copula")
    row = np.array([[0.3, 0.6, 0.5]])
    share = np.mean((indep[:, 0] <= 0.3) & (indep[:, 1] <= 0.6))
    assert abs(g.conjunction(row, [0, 1], [])[0] - share) < 0.02  # "x high AND y high" = share below in both
    share = np.mean((indep[:, 0] <= 0.3) & (indep[:, 1] > 0.6))
    assert abs(g.conjunction(row, [0], [1])[0] - share) < 0.02  # "x high AND NOT y high" = below in x, above in y


@pytest.mark.parametrize("tnorm", ["copula", "gumbel"])
@pytest.mark.parametrize("kind", ["regression", "binary"])
def test_studies_run_with_a_fitted_copula(toy_frame, tnorm, kind):
    c = StudyConfig.from_dict(
        {
            "name": "t",
            "data": {"source": "toy"},
            "task": {"kind": kind},
            "evaluation": {"n_splits": 3},
            "iba": {"tnorm": tnorm, "max_literals": 3, "search": "abc", "budget": 30},
        }
    )
    r = run_study(c, frame=toy_frame)
    assert np.isfinite(list(r.metrics.values())[0])
    assert r.splits[0].info["_space"].gp is not None


def test_unknown_generalized_product():
    with pytest.raises(ValueError, match="tnorm"):
        StudyConfig.from_dict({"iba": {"tnorm": "frank"}})
