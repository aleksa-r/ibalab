import numpy as np

from ibalab.algebra import PredicateScaler, conjunction


def test_conjunction_product_and_negation():
    X = np.array([[0.8, 0.3], [0.5, 0.5]])
    np.testing.assert_allclose(conjunction(X, [0], [1]), [0.8 * 0.7, 0.25])


def test_minimum_tnorm():
    X = np.array([[0.8, 0.3]])
    np.testing.assert_allclose(conjunction(X, [0, 1], [], tnorm="minimum"), [0.3])


def test_scaler_range_and_nan():
    X = np.array([[1.0], [2.0], [3.0], [np.nan]])
    for method in ("rank", "minmax"):
        P = PredicateScaler(method, eps=0.01).fit(X[:3]).transform(X)
        assert np.nanmin(P) >= 0.01 and np.nanmax(P) <= 0.99
        assert P[3, 0] == 0.5
        assert P[0, 0] < P[1, 0] < P[2, 0]


def test_gbp_keeps_boolean_laws_for_graded_values():
    """Radojević's IBA: excluded middle and contradiction hold for any value, unlike min/max fuzzy logic."""
    x = np.array([[0.3], [0.7], [0.5]])
    a_and_not_a = conjunction(x, [0], [0])
    np.testing.assert_allclose(a_and_not_a, 0.0)  # a ∧ ¬a = 0
    a_or_not_a = x[:, 0] + (1 - x[:, 0]) - a_and_not_a  # (a ∨ ¬a)⊗ = a + ¬a − (a ∧ ¬a)⊗
    np.testing.assert_allclose(a_or_not_a, 1.0)


def test_minimum_negation_by_inclusion_exclusion():
    X = np.array([[0.8, 0.3, 0.6]])
    # (a ∧ ¬b ∧ ¬c)⊗ with min: a − a⊗b − a⊗c + a⊗b⊗c
    expect = 0.8 - 0.3 - 0.6 + 0.3
    np.testing.assert_allclose(conjunction(X, [0], [1, 2], tnorm="minimum"), [max(expect, 0.0)])
