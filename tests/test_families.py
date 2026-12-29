"""Count, ordered-grade and time-to-event regression as the model on top (``estimator.family``)."""

import numpy as np
import pandas as pd
import pytest

from ibalab.config import StudyConfig
from ibalab.data.frame import Frame
from ibalab.evaluation import concordance, poisson_deviance, weighted_kappa
from ibalab.families import Cox, Ordinal, Poisson
from ibalab.pipeline import run_study

W = np.array([0.8, -0.5, 0.0])


@pytest.fixture
def X():
    return np.random.default_rng(0).normal(size=(6000, 3))


def test_poisson_recovers_weights_and_predicts_the_mean(X):
    mu = np.exp(1.0 + X @ W)
    m = Poisson(C=1e6).fit(X, np.random.default_rng(1).poisson(mu))
    assert np.allclose(m.coef_, W, atol=0.05)
    assert np.corrcoef(m.predict(X), mu)[0, 1] > 0.99


def test_ordinal_recovers_weights_and_probabilities_sum_to_one(X):
    z = X @ W + np.random.default_rng(1).logistic(size=len(X))
    y = np.digitize(z, [-1.0, 0.5, 2.0])
    m = Ordinal(C=1e6).fit(X, y)
    assert np.allclose(m.coef_, W, atol=0.08)
    assert np.allclose(m.cuts_, [-1.0, 0.5, 2.0], atol=0.12)
    P = m.predict_proba(X)
    assert np.allclose(P.sum(1), 1) and (P >= 0).all()
    assert np.allclose(P.mean(0), np.bincount(y) / len(y), atol=0.01)


def test_ordinal_with_two_grades_is_logistic_regression(X):
    from sklearn.linear_model import LogisticRegression

    y = (X @ W + np.random.default_rng(1).logistic(size=len(X)) > 0.3).astype(int)
    ref = LogisticRegression(max_iter=1000, tol=1e-8).fit(X, y)
    m = Ordinal(C=1.0).fit(X, y)
    assert np.allclose(m.coef_, ref.coef_[0], atol=1e-3)
    assert np.allclose(m.predict(X), ref.predict_proba(X)[:, 1], atol=1e-3)


def test_cox_recovers_weights_and_the_time_up_to_the_horizon(X):
    # exponential times with hazard exp(-X w) / 50, so a positive weight means a longer time
    rate = np.exp(-(X @ W)) / 50
    t = np.random.default_rng(1).exponential(1 / rate)
    m = Cox(C=1e6, horizon=100).fit(X, np.minimum(t, 100))
    assert np.allclose(m.coef_, W, atol=0.06)
    truth = (1 - np.exp(-rate * 100)) / rate  # E[min(T, 100)]
    assert np.abs(m.predict(X) - truth).mean() < 1.5
    assert m.predict(X).min() >= 0 and m.predict(X).max() <= 100


def test_cox_without_inputs_that_matter_is_the_nelson_aalen_curve():
    t = np.array([1.0, 2.0, 2.0, 3.0, 5.0])  # the last row is censored at the horizon
    m = Cox(horizon=5).fit(np.zeros((5, 1)), t)
    H = np.cumsum([1 / 5, 2 / 4, 1 / 2, 0])
    assert np.allclose(m.survival(np.zeros((1, 1)))[0], np.exp(-H))
    area = 1 + np.exp(-H[0]) * 1 + np.exp(-H[1]) * 1 + np.exp(-H[2]) * 2
    assert m.predict(np.zeros((1, 1)))[0] == pytest.approx(area)


def test_bad_targets_are_refused():
    X = np.zeros((4, 1))
    with pytest.raises(ValueError, match="negative"):
        Poisson().fit(X, np.array([-1, 0, 1, 2]))
    with pytest.raises(ValueError, match="no event"):
        Cox(horizon=5).fit(X, np.full(4, 9.0))


def test_metrics():
    y = np.array([0, 1, 2, 2])
    assert poisson_deviance(y, y) == pytest.approx(0, abs=1e-5)
    assert weighted_kappa(y, y + 0.2) == 1
    assert concordance(y, y) == 1 and concordance(y, -y) == 0 and concordance(y, np.zeros(4)) == 0.5
    assert concordance(np.array([1, 1, 3]), np.array([5.0, 1.0, 5.0])) == 0.75  # equal targets are no pair


def study(frame, family="auto", params=None, **evaluation):
    cfg = StudyConfig.from_dict(
        {
            "data": {"source": "toy"},
            "evaluation": {"n_splits": 3, **evaluation},
            "estimator": {"family": family, "params": params or {}},
        }
    )
    return run_study(cfg, frame)


@pytest.fixture
def frame():
    rng = np.random.default_rng(0)
    df = pd.DataFrame(rng.uniform(size=(900, 4)), columns=list("abcd"))
    z = 2 * df.a * (1 - df.b)
    df["count"] = rng.poisson(np.exp(z)).astype(float)
    df["grade"] = np.digitize(z + 0.3 * rng.logistic(size=900), [0.3, 0.8, 1.3]).astype(float)
    df["time"] = np.minimum(rng.exponential(60 * np.exp(z)), 125)
    return Frame(df, list("abcd"), {"regression": "count"}, {"one": ["a", "b"], "two": ["c", "d"]}, time_series=False)


@pytest.mark.parametrize(
    "target, family, params, metric",
    [
        ("count", "poisson", {}, "poisson_deviance"),
        ("grade", "ordinal", {"C": 10}, "weighted_kappa"),
        ("time", "cox", {"horizon": 125}, "concordance"),
    ],
)
def test_a_study_with_each_family(frame, target, family, params, metric):
    frame.targets["regression"] = target
    r = study(frame, family, params, extra_metrics=[metric])
    ridge = study(frame)
    assert np.isfinite(r.metrics[metric]) and metric in r.split_metrics[0] and metric not in ridge.metrics
    assert r.metrics["r2"] > 0.05 and r.metrics["rmse"] < 1.05 * ridge.metrics["rmse"]
    # the same statements: only the model on top changes
    assert [s.info["formula"] for s in r.splits] == [s.info["formula"] for s in ridge.splits]
    assert set(r.splits[0].info["coefficients"]) == set(r.splits[0].info["feature_names"])


def test_off_by_default_and_out_of_the_fingerprint():
    c = StudyConfig()
    assert c.estimator.family == "auto" and c.evaluation.extra_metrics == []
    # recorded before the option existed
    assert c.fingerprint() == "a47d0616e1df"
    on = StudyConfig.from_dict({"estimator": {"family": "poisson"}})
    assert on.fingerprint() != c.fingerprint()


@pytest.mark.parametrize(
    "d",
    [
        {"estimator": {"family": "gamma"}},
        {"estimator": {"family": "poisson", "name": "lightgbm"}},
        {"estimator": {"family": "cox"}, "task": {"kind": "binary"}},
        {"evaluation": {"extra_metrics": ["auc"]}},
    ],
)
def test_wrong_options_are_refused(d):
    with pytest.raises(ValueError):
        StudyConfig.from_dict(d)
