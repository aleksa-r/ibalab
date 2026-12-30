import importlib.util
from pathlib import Path

import numpy as np
import pytest

spec = importlib.util.spec_from_file_location(
    "e48", Path(__file__).resolve().parents[1] / "scripts" / "e48_readability.py"
)
e48 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(e48)


def test_strongest_terms_carry_the_share():
    imp = np.array([1.0, 6.0, 0.5, 2.5])
    assert e48.strongest(imp, 0.9).tolist() == [1, 3, 0]
    assert e48.strongest(imp, 0.6).tolist() == [1]
    assert e48.strongest(np.zeros(3)).tolist() == []


def test_budget_counts_parts_and_keeps_the_strongest():
    imp, parts = np.array([5.0, 4.0, 3.0, 0.0]), [2, 2, 1, 1]
    assert e48.within_budget(imp, parts, 3) == [0, 2]  # the second heat map no longer fits, the curve does
    assert e48.within_budget(imp, parts, 1) == [2]
    assert e48.within_budget(imp, [2, 2, 2, 2], 1) == [0]


def test_a_term_is_shared_among_its_inputs():
    C = np.array([[[2.0], [3.0]]])
    A = e48.per_input(C, [["a", "b"], ["b"]], ["a", "b"])
    assert A[0, :, 0].tolist() == [1.0, 4.0]


def test_agreement_bounds():
    A = np.array([[1.0, -2.0], [0.5, 0.0]])
    assert e48.agreement(A, A) == 1.0
    assert e48.agreement(A, -A) == 0.0
    assert e48.agreement(A, np.zeros_like(A)) == 0.0


@pytest.mark.parametrize("clf", [False, True])
def test_tree_steps_add_up_to_the_prediction(clf):
    from sklearn.tree import DecisionTreeClassifier, DecisionTreeRegressor

    rng = np.random.default_rng(0)
    X = rng.normal(size=(300, 3))
    y = X[:, 0] * X[:, 1] + X[:, 2]
    m = (DecisionTreeClassifier if clf else DecisionTreeRegressor)(max_depth=4, random_state=0)
    m.fit(X, (y > 0).astype(int) if clf else y)
    A = e48.tree_contributions(m, X, ["a", "b"], ["a", "b", "b"], clf)
    p = m.predict_proba(X)[:, 1] if clf else m.predict(X)
    root = m.tree_.value[0, 0]
    start = root[1] / root.sum() if clf else root[0]
    assert np.allclose(start + A.sum(axis=(1, 2)), p)


def test_holm():
    assert np.allclose(e48.holm([0.01, 0.04, 0.03, 0.5]), [0.04, 0.09, 0.09, 0.5])


def test_literal_text_loses_only_its_cut_value():
    assert e48.CUT.sub("", "body mass above -3.5e-05") == "body mass"
    assert e48.CUT.sub("", "smoker is yes") == "smoker is yes"


def test_the_cut_ebm_learns_the_event_of_its_own_training_part(monkeypatch):
    """The event is "above the training part's 80 % quantile": the raw target must not reach the cut EBM.

    A stand-in takes EBM's place, so the test also runs where the baselines are not installed."""
    from types import SimpleNamespace

    seen = {}

    class StandIn:
        def __init__(self, name, task, params, seed):
            self.model_ = SimpleNamespace(term_features_=[(0,)])

        def fit(self, Z, y):
            seen["y"] = y
            return self

        def predict(self, Z):
            return np.zeros(len(Z))

    monkeypatch.setattr(e48, "Estimator", StandIn)
    rng = np.random.default_rng(0)
    Z, y_raw = rng.normal(size=(400, 3)), rng.normal(size=400)
    train, test = np.arange(300), np.arange(300, 400)
    prep = SimpleNamespace(y_raw=y_raw, cfg=SimpleNamespace(task=SimpleNamespace(threshold_quantile=0.8)))
    full = SimpleNamespace(name="ebm", task="binary", params={}, seed=0)
    full.model_ = SimpleNamespace(term_features_=[(0,), (1,), (2,)])
    e48.refit_ebm(full, Z, train, test, None, [0], "binary", prep)
    assert seen["y"].tolist() == (y_raw[train] > np.quantile(y_raw[train], 0.8)).astype(float).tolist()


def test_cut_settings_keep_only_the_named_terms():
    p = e48.cut_params({"outer_bags": 4, "interactions": 10}, [(2,), (0, 1)], 4)
    assert p == {"outer_bags": 4, "interactions": [(0, 1)], "exclude": [(0,), (1,), (3,)]}
