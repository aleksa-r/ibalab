"""Fixes before the expansion: link-consistent search, unique statements, stable ties in the grouping."""

import numpy as np
import pandas as pd

from ibalab.config import LATER_IBA_DEFAULTS, StudyConfig
from ibalab.formula import PredicateSpace
from ibalab.grouping import auto_groups
from ibalab.search import Fitness, unique_statements


def _cfg(**iba):
    return StudyConfig.from_dict({"name": "t", "data": {"source": "toy"}, "task": {"kind": "regression"},
                                  "evaluation": {"n_splits": 3}, "iba": {"seed": 0, **iba}})


def test_defaults_keep_fingerprints():
    for k in ("search_link", "unique_statements", "stable_ties"):
        assert LATER_IBA_DEFAULTS[k] is False
    assert _cfg(search_link=False, unique_statements=False, stable_ties=False).fingerprint() == _cfg().fingerprint()


def test_unique_statements_empties_a_repeat():
    P = np.random.default_rng(0).uniform(0.01, 0.99, size=(20, 2))
    space = PredicateSpace(P, ["a", "b"], ["g", "g (2)"], [[0, 1], [0, 1]], [False, True])
    s = frozenset({(0, True)})
    assert unique_statements(space, (s, s)) == (s, None)
    t = frozenset({(1, False)})
    assert unique_statements(space, (s, t)) == (s, t)


def test_fitness_with_log_link_differs_and_repeat_costs_nothing():
    rng = np.random.default_rng(1)
    P = rng.uniform(0.01, 0.99, size=(120, 2))
    y = (P[:, 0] > 0.5).astype(float)
    space = PredicateSpace(P, ["a", "b"], ["g", "g (2)"], [[0, 1], [0, 1]], [False, True])
    folds = [(np.arange(0, 80), np.arange(80, 120)), (np.arange(40, 120), np.arange(0, 40))]
    from ibalab.estimators import quick_loss

    s = frozenset({(0, True)})
    plain = Fitness(space, y, folds, quick_loss("binary"))
    logged = Fitness(space, y, folds, quick_loss("binary"), link="log")
    assert plain((s, None)) != logged((s, None))
    uniq = Fitness(space, y, folds, quick_loss("binary"), unique=True)
    assert uniq((s, s)) == uniq((s, None))


def test_stable_grouping_is_deterministic():
    rng = np.random.default_rng(2)
    base = rng.normal(size=(300, 3))
    X = pd.DataFrame(np.hstack([base, base + rng.normal(scale=0.3, size=(300, 3))]), columns=list("abcdef"))
    g1 = auto_groups(X, stable=True)
    g2 = auto_groups(X, stable=True)
    assert g1 == g2 and sum(len(v) for v in g1.values()) == 6
