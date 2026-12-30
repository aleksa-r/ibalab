"""Rule transfer: statements and weights learned on one dataset, scored as they are on another."""

import numpy as np
import pytest

from ibalab.config import LATER_IBA_DEFAULTS, StudyConfig
from ibalab.pipeline import run_study


def _cfg(kind, **iba):
    return StudyConfig.from_dict(
        {
            "name": "t",
            "data": {"source": "toy"},
            "task": {"kind": kind},
            "evaluation": {"n_splits": 3},
            "iba": {"seed": 0, **iba},
        }
    )


@pytest.mark.parametrize("kind", ["regression", "binary"])
def test_frozen_weights_reproduce_the_fitted_model(toy_frame, kind):
    fitted = run_study(_cfg(kind), frame=toy_frame)
    last = fitted.splits[-1].info
    lm = last["linear_model"]
    assert set(lm["weights"]) == set(last["formula"]) and np.isfinite(lm["intercept"])
    frozen = run_study(
        _cfg(
            kind,
            init="manual",
            manual_formula=last["formula_dict"],
            weights="manual",
            manual_weights=lm["weights"],
            manual_intercept=lm["intercept"],
        ),
        frame=toy_frame,
    )
    # the same statements with the same weights on the same rows give the same predictions
    np.testing.assert_allclose(frozen.splits[-1].pred, fitted.splits[-1].pred, atol=1e-8)
    assert frozen.splits[-1].info["coefficients"].keys() == last["coefficients"].keys()
    assert frozen.splits[-1].info["unweighted"] == []
    assert frozen.splits[-1].info["unused_weights"] == []
    # on the earlier splits the statements are kept but the weights were fitted on more rows: not identical
    assert not np.allclose(frozen.splits[0].pred, fitted.splits[0].pred)


def test_frozen_weights_ignore_training_labels(toy_frame):
    """A frozen model learns nothing from the target's training rows but the attributes' scaling."""
    base = _cfg("regression")
    fitted = run_study(base, frame=toy_frame)
    last = fitted.splits[-1].info
    frozen_cfg = dict(
        init="manual",
        manual_formula=last["formula_dict"],
        weights="manual",
        manual_weights=last["linear_model"]["weights"],
        manual_intercept=last["linear_model"]["intercept"],
    )
    a = run_study(_cfg("regression", **frozen_cfg), frame=toy_frame)
    shuffled = toy_frame
    shuffled.df = shuffled.df.copy()
    shuffled.df["y"] = np.random.default_rng(1).permutation(shuffled.df["y"].to_numpy())
    b = run_study(_cfg("regression", **frozen_cfg), frame=shuffled)
    np.testing.assert_allclose(a.splits[-1].pred, b.splits[-1].pred)


def test_manual_weights_need_iba_and_a_single_target():
    with pytest.raises(ValueError):
        _cfg("multiclass", weights="manual")
    with pytest.raises(ValueError):
        _cfg("regression", weights="manual", representation="raw")
    with pytest.raises(ValueError):
        _cfg("regression", weights="frozen")


def test_default_weights_keep_old_fingerprints():
    a = StudyConfig.from_dict({"data": {"source": "occupancy"}})
    d = a.to_dict()
    for k in ("weights", "manual_weights", "manual_intercept"):
        d["iba"].pop(k)
    for k in LATER_IBA_DEFAULTS:  # later options (E24 onwards), left out at their defaults
        d["iba"].pop(k)
    d["estimator"].pop("calibration")
    d["estimator"].pop("family")
    d["evaluation"].pop("extra_metrics")
    d["embeddings"].pop("group_size")  # E38
    d["embeddings"].pop("block_modes")  # E38 stage 2
    d["embeddings"].pop("probe")
    # the fingerprint of a study without the new options is the fingerprint of the same study before they existed
    import hashlib
    import json

    d.pop("name")
    d["transforms"].pop("select")
    d["transforms"].pop("candidates")
    d["task"].pop("labels")
    d["evaluation"].pop("windows")
    d["iba"].pop("about")
    d["iba"].pop("link")
    d["iba"].pop("statements")
    old = hashlib.sha256(json.dumps(d, sort_keys=True, default=str).encode()).hexdigest()[:12]
    assert a.fingerprint() == old
    manual = {"weights": "manual", "manual_weights": {"x": 1.0}}
    b = StudyConfig.from_dict({"data": {"source": "occupancy"}, "iba": manual})
    assert b.fingerprint() != a.fingerprint()


def test_frozen_weights_record_what_the_target_lacks(toy_frame):
    """A literal on a variable the target lacks is dropped; a statement that loses every literal disappears and its
    weight is unused; a statement the source had no weight for gets weight 0. All three are recorded."""
    fitted = run_study(_cfg("regression"), frame=toy_frame)
    last = fitted.splits[-1].info
    formula = {
        g: {"asserted": list(f["asserted"]), "negated": list(f["negated"])} for g, f in last["formula_dict"].items()
    }
    groups = list(formula)
    gone, kept = groups[0], groups[1]
    formula[gone] = {"asserted": ["no_such_column"], "negated": []}  # every literal unavailable: no statement
    weights = {g: w for g, w in last["linear_model"]["weights"].items() if g != kept}  # no weight for one statement
    frozen = run_study(
        _cfg(
            "regression",
            init="manual",
            manual_formula=formula,
            weights="manual",
            manual_weights=weights,
            manual_intercept=last["linear_model"]["intercept"],
        ),
        frame=toy_frame,
    )
    info = frozen.splits[-1].info
    assert gone not in info["formula"] and info["unused_weights"] == [gone]
    assert info["unweighted"] == [kept] and info["coefficients"][kept] == 0.0
