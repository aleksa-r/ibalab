"""Estimator tuning on top of IBA, the bounded log link, temperature calibration, consensus formulas and formulas
shared by several labels (E23-E26)."""

import numpy as np
import pytest

from ibalab.config import LATER_IBA_DEFAULTS, StudyConfig
from ibalab.data.frame import Frame
from ibalab.pipeline import apply_temperature, run_study, vote


def cfg(kind, estimator=None, **iba):
    return StudyConfig.from_dict(
        {
            "name": "t",
            "data": {"source": "toy"},
            "task": {"kind": kind},
            "evaluation": {"n_splits": 3},
            "iba": {"seed": 0, **iba},
            "estimator": estimator or {},
        }
    )


def test_new_options_at_their_defaults_keep_old_fingerprints():
    c = cfg("binary")
    d = c.to_dict()
    for k in ("link_floor", "consensus", "consensus_share", "shared_labels"):
        assert k in d["iba"]
    # the defaults are left out of the hash, so records made before these options existed stay current
    import hashlib
    import json

    d.pop("name")
    d["transforms"].pop("select")
    d["transforms"].pop("candidates")
    d["task"].pop("labels")
    d["evaluation"].pop("windows")
    for k in ("about", "link", "statements", "weights", "manual_weights", "manual_intercept", "link_floor"):
        d["iba"].pop(k)
    for k in LATER_IBA_DEFAULTS:
        d["iba"].pop(k, None)
    d["estimator"].pop("calibration")
    d["estimator"].pop("family")
    d["evaluation"].pop("extra_metrics")
    d["embeddings"].pop("group_size")  # E38
    d["embeddings"].pop("block_modes")  # E38 stage 2
    d["embeddings"].pop("probe")
    assert c.fingerprint() == hashlib.sha256(json.dumps(d, sort_keys=True, default=str).encode()).hexdigest()[:12]
    assert cfg("binary", link_floor=0.01).fingerprint() != c.fingerprint()
    assert cfg("binary", {"calibration": "temperature"}).fingerprint() != c.fingerprint()


def test_logistic_penalty_on_top_of_formulas_changes_the_fit(toy_frame):
    loose = run_study(cfg("binary", {"params": {"C": 10.0}}), frame=toy_frame).metrics["log_loss"]
    tight = run_study(cfg("binary", {"params": {"C": 0.001}}), frame=toy_frame).metrics["log_loss"]
    assert np.isfinite(loose) and tight > loose  # a near-zero C shrinks the weights towards the base rate


def test_bounded_log_link_limits_confidence(toy_frame):
    kw = dict(per_class=True, about=True, link="log", max_literals=3)
    free = run_study(cfg("multiclass", **kw), frame=toy_frame)
    bounded = run_study(cfg("multiclass", link_floor=0.2, **kw), frame=toy_frame)
    pmin = lambda r: min(float(s.pred.min()) for s in r.splits)  # noqa: E731
    assert np.isfinite(bounded.metrics["log_loss"])
    assert pmin(bounded) >= pmin(free)


@pytest.mark.parametrize("kind", ["binary", "multiclass"])
def test_temperature_calibration(toy_frame, kind):
    res = run_study(cfg(kind, {"calibration": "temperature"}), frame=toy_frame)
    assert np.isfinite(res.metrics["log_loss"])
    assert all(0.05 <= s.info["temperature"] <= 20 for s in res.splits)


def test_apply_temperature_keeps_the_ranking():
    p = np.array([0.1, 0.4, 0.8, 0.99])
    for t in (0.5, 1.0, 3.0):
        q = apply_temperature(p, t, "binary")
        assert np.all(np.diff(q) > 0)
    assert np.allclose(apply_temperature(p, 1.0, "binary"), p)
    P = np.array([[0.7, 0.2, 0.1], [0.1, 0.1, 0.8]])
    Q = apply_temperature(P, 2.0, "multiclass")
    assert np.allclose(Q.sum(1), 1) and Q[0, 0] < P[0, 0] and np.argmax(Q[1]) == 2


def test_vote_keeps_what_most_parts_choose():
    from ibalab.formula import PredicateSpace

    space = PredicateSpace(np.zeros((3, 4)), list("abcd"), ["g1", "g2"], [[0, 1], [2, 3]])
    a, na, b = (0, True), (0, False), (1, True)
    sols = [(frozenset([a, b]), None), (frozenset([a]), frozenset([(0, True)])), (frozenset([a]), None)]
    out = vote(sols, space, 2, 0.5)
    assert out[0] == frozenset([a]) and out[1] is None
    # never a literal and its negation together; the most frequent one when none reaches the share
    out = vote([(frozenset([a]), None), (frozenset([na]), None)], space, 2, 0.6)
    assert out[0] in (frozenset([a]), frozenset([na]))


def test_consensus_formula_finds_planted_formula(toy_frame):
    res = run_study(cfg("regression", search="abc", budget=40, consensus=3), frame=toy_frame)
    assert res.metrics["r2"] > 0.5
    info = res.splits[-1].info
    assert "b NOT high" in info["formula"]["first"]
    assert info["search"]["consensus"]["parts"] == 3


def _multilabel_frame(toy_frame):
    df = toy_frame.df.copy()
    df["l_a"] = (df["a"] > 0).astype(int)
    df["l_a2"] = (df["a"] > 0.5).astype(int)
    df["l_c"] = (df["c"] > 0.5).astype(int)
    return Frame(
        df=df,
        features=toy_frame.features,
        targets={"multilabel": "labels"},
        groups=toy_frame.groups,
        time_series=False,
        meta={"labels": ["l_a", "l_a2", "l_c"]},
    )


def test_shared_formulas_across_labels(toy_frame):
    fr = _multilabel_frame(toy_frame)
    base = {"name": "ml", "task": {"kind": "multilabel"}, "evaluation": {"n_splits": 2}}
    per = run_study(StudyConfig.from_dict(base), frame=fr)
    shared = run_study(StudyConfig.from_dict({**base, "iba": {"shared_labels": True}}), frame=fr)
    s0 = shared.splits[0].info
    assert set(s0["weights_per_label"]) == {"l_a", "l_a2", "l_c"}
    assert s0["n_literals"] <= per.splits[0].info["n_literals"]
    assert shared.metrics["macro_roc_auc"] > 0.8
    searched = run_study(
        StudyConfig.from_dict({**base, "iba": {"shared_labels": True, "search": "abc", "budget": 30}}), frame=fr
    )
    assert np.isfinite(searched.metrics["log_loss"])


def test_shared_labels_needs_multilabel():
    with pytest.raises(ValueError):
        cfg("binary", shared_labels=True)
