import numpy as np
import pytest

from ibalab.formula import PredicateSpace, n_literals
from ibalab.search import Fitness, abc, decode, differential_evolution, encode, pso


def _space(n=200, seed=0):
    rng = np.random.default_rng(seed)
    P = np.clip(rng.random((n, 6)), 0.01, 0.99)
    return PredicateSpace(P, list("abcdef"), ["g1", "g2"], [[0, 1, 2], [3, 4, 5]]), P


def _fitness(space, P):
    y = P[:, 0] * (1 - P[:, 1]) + 0.3 * P[:, 4]  # planted: g1 = a AND NOT b, g2 = e
    idx = np.arange(len(y))
    folds = [(idx[idx % 3 != k], idx[idx % 3 == k]) for k in range(3)]

    def loss(Ztr, ytr, Zva, yva):
        A = np.column_stack([Ztr, np.ones(len(Ztr))])
        w = np.linalg.lstsq(A, ytr, rcond=None)[0]
        return float(np.mean((np.column_stack([Zva, np.ones(len(Zva))]) @ w - yva) ** 2))

    return Fitness(space, y, folds, loss, penalty=0.0)


def test_code_round_trip_respects_limits():
    space, _ = _space()
    rng = np.random.default_rng(1)
    sol = (frozenset({(0, True), (1, False)}), frozenset({(1, True)}))
    assert decode(space, encode(space, sol, rng), 2) == sol
    x = np.array([0.9, -0.8, 0.7, 0.1, -0.2, 0.3])
    assert decode(space, x, 2) == (frozenset({(0, True), (1, False)}), None)  # largest two kept; g2 off


@pytest.mark.parametrize("search", [abc, pso, differential_evolution])
def test_searches_find_the_planted_formula(search):
    space, P = _space()
    fit = _fitness(space, P)
    start = (frozenset({(2, True)}), None)
    best = search(fit, start, 150, np.random.default_rng(0), 2)
    assert fit(best) <= fit(start)
    assert best[0] == frozenset({(0, True), (1, False)})
    assert n_literals(best) <= 4


def test_searches_are_reproducible():
    space, P = _space()
    a = pso(_fitness(space, P), (None, None), 80, np.random.default_rng(3), 2)
    b = pso(_fitness(space, P), (None, None), 80, np.random.default_rng(3), 2)
    assert a == b


def test_second_statement_per_group_starts_empty():
    space, _ = _space()
    wide = space.with_statements(2)
    assert wide.groups == ["g1", "g1 (2)", "g2", "g2 (2)"] and wide.is_extra(1) and not wide.is_extra(0)
    assert wide.members[1] == space.members[0]
