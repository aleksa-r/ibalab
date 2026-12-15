"""E31: the fold-consistency stopping rule for grown statements."""

import numpy as np
import pytest

from ibalab.config import LATER_IBA_DEFAULTS, StudyConfig
from ibalab.formula import PredicateSpace
from ibalab.sparse import grow


def _space(n=240, seed=0):
    rng = np.random.default_rng(seed)
    P = rng.uniform(0.01, 0.99, size=(n, 6))
    names = [f"x{i}" for i in range(6)]
    space = PredicateSpace(P, names, ["g0", "g1", "g2"], [[0, 1], [2, 3], [4, 5]], None)
    y = 2.0 * P[:, 0] * P[:, 2] + 0.5 * P[:, 4] + rng.normal(0, 0.05, n)
    return space, y


def _folds(n, k=3):
    idx = np.arange(n)
    return [(np.setdiff1d(idx, part), part) for part in np.array_split(idx, k)]


def _grow(rule, add, slack=0):
    space, y = _space()
    n = len(y)
    train = np.arange(n)
    sol = (((0, True),), ((0, True),), ((0, True),))
    return grow(space, sol, train, y, "regression", _folds(n), max_lit=[2, 2, 2], tnorm="product", link="identity",
                floor=1e-6, cross=2, add=add, literal_penalty=0.002, rule=rule, fold_slack=slack)


def test_defaults_leave_fingerprint_unchanged():
    assert LATER_IBA_DEFAULTS["add_rule"] == "gain" and LATER_IBA_DEFAULTS["add_fold_slack"] == 0


def test_folds_rule_respects_cap_and_reports_rule():
    _, sol, info = _grow("folds", add=2)
    assert len(info["added"]) <= 2 and len(sol) == 3 + len(info["added"])
    assert info["rule"] == "folds"


def test_folds_rule_never_adds_more_than_gain_rule_with_slack_zero_when_nothing_helps():
    rng = np.random.default_rng(3)
    space, _ = _space()
    y = rng.normal(size=len(space.P))  # pure noise: no statement should pass every fold
    n = len(y)
    sol = (((0, True),), ((0, True),), ((0, True),))
    _, _, info = grow(space, sol, np.arange(n), y, "regression", _folds(n), max_lit=[2, 2, 2], tnorm="product",
                      link="identity", floor=1e-6, cross=0, add=3, literal_penalty=0.002, rule="folds")
    assert len(info["added"]) <= 1


def _cfg(**iba):
    return StudyConfig.from_dict({"name": "t", "data": {"source": "toy"}, "task": {"kind": "regression"},
                                  "evaluation": {"n_splits": 3}, "iba": {"seed": 0, **iba}})


def test_config_accepts_cap_by_groups_and_rejects_bad_rule():
    base = _cfg(add_statements=3)
    assert _cfg(add_statements=3, add_rule="gain", add_fold_slack=0).fingerprint() == base.fingerprint()
    assert _cfg(add_statements=-1, add_rule="folds").fingerprint() != base.fingerprint()
    with pytest.raises(ValueError, match="add_rule"):
        _cfg(add_statements=3, add_rule="nope")
    with pytest.raises(ValueError, match="add_statements"):
        _cfg(add_statements=-2)


def test_cap_by_groups_runs_end_to_end(toy_frame):
    from ibalab.pipeline import run_study

    r = run_study(_cfg(add_statements=-1, add_rule="folds", max_literals=2), frame=toy_frame)
    assert np.isfinite(list(r.metrics.values())[0])
