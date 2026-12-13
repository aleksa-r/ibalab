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
