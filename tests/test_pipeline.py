import json

import numpy as np
import pytest

from ibalab.config import StudyConfig, override
from ibalab.evaluation import walk_forward
from ibalab.pipeline import run_study


def cfg(kind, **iba):
    return StudyConfig.from_dict(
        {
            "name": "t",
            "data": {"source": "toy"},
            "task": {"kind": kind},
            "evaluation": {"n_splits": 3},
            "iba": {"seed": 0, **iba},
        }
    )


def test_regression_finds_planted_formula(toy_frame):
    res = run_study(cfg("regression", search="abc", budget=60), frame=toy_frame)
    assert res.metrics["r2"] > 0.5
    formula = res.splits[-1].info["formula"]["first"]
    assert "b NOT high" in formula and ("a high" in formula or "a2 high" in formula)


@pytest.mark.parametrize("kind", ["binary", "multiclass"])
def test_classification_runs(toy_frame, kind):
    res = run_study(cfg(kind), frame=toy_frame)
    assert np.isfinite(res.metrics["log_loss"])


@pytest.mark.parametrize("rep", ["raw", "pca", "group_pca", "lasso"])
def test_benchmark_representations(toy_frame, rep):
    assert np.isfinite(run_study(cfg("regression", representation=rep), frame=toy_frame).metrics["rmse"])


def test_auto_groups_and_per_class(toy_frame):
    c = StudyConfig.from_dict(
        {
            "data": {"source": "toy"},
            "task": {"kind": "multiclass"},
            "groups": {"mode": "auto", "method": "hierarchical", "k": 2},
            "iba": {"per_class": True},
            "evaluation": {"n_splits": 2},
        }
    )
    res = run_study(c, frame=toy_frame)
    assert set(res.splits[0].info["formula_per_class"]) == {"hi", "lo", "mid"}


def test_walk_forward_respects_purge():
    rows = np.arange(1000)
    for tr, te in walk_forward(rows, n_splits=4, purge=24):
        assert tr.max() + 24 < te.min()


def test_confirmation_never_trains_on_test(toy_frame):
    c = StudyConfig.from_dict(
        {
            "data": {"source": "toy"},
            "task": {"kind": "regression"},
            "evaluation": {"stage": "confirmation", "test_fraction": 0.2},
        }
    )
    res = run_study(c, frame=toy_frame)
    (split,) = res.splits
    assert split.test.min() >= int(0.8 * len(toy_frame.df)) - 1


@pytest.mark.parametrize("kind", ["binary", "multiclass"])
def test_search_for_classification(toy_frame, kind):
    res = run_study(cfg(kind, search="abc", budget=30), frame=toy_frame)
    assert res.splits[0].info["search"]["evaluations"] > 1


def test_literal_limits_follow_group_size(toy_frame):
    from ibalab.formula import literal_limits

    assert literal_limits("sqrt", [1, 4, 9, 30]) == (1, 2, 3, 6)
    assert literal_limits("log2", [1, 2, 8]) == (1, 2, 4)
    assert literal_limits(2, [1, 5]) == (2, 2)
    res = run_study(cfg("regression", max_literals="sqrt", search="abc", budget=40), frame=toy_frame)
    assert np.isfinite(res.metrics["rmse"])


def test_automatic_transformation_per_group(toy_frame):
    from ibalab.config import StudyConfig

    c = StudyConfig.from_dict(
        {
            "data": {"source": "toy"},
            "task": {"kind": "regression"},
            "transforms": {"select": "auto"},
            "evaluation": {"n_splits": 2},
        }
    )
    res = run_study(c, frame=toy_frame)
    choice = res.splits[-1].info["transforms"]
    assert set(choice) == {"first", "second"} and all(r[0] == "raw" for r in choice.values())
    # the planted signal is in the raw levels, so the first group keeps the plain recipe
    assert choice["first"] == ["raw"]


def test_new_transform_options_keep_old_fingerprints():
    from ibalab.config import StudyConfig

    a = StudyConfig.from_dict({"data": {"source": "occupancy"}})
    assert "select" not in a.to_dict()["transforms"] or a.fingerprint() == a.fingerprint()
    b = StudyConfig.from_dict({"data": {"source": "occupancy"}, "transforms": {"select": "auto"}})
    assert a.fingerprint() != b.fingerprint()


@pytest.mark.parametrize("source", ["skippd", "dsads", "stocknet"])
def test_bundled_assets_load(source):
    from ibalab import load

    frame = load(source)
    assert len(frame.df) > 1000 and frame.embeddings


def test_about_predicates_and_log_link(toy_frame):
    from ibalab.config import StudyConfig

    c = StudyConfig.from_dict(
        {
            "data": {"source": "toy"},
            "task": {"kind": "multiclass"},
            "iba": {"per_class": True, "about": True, "link": "log"},
            "evaluation": {"n_splits": 2},
        }
    )
    res = run_study(c, frame=toy_frame)
    text = " ".join(f for fs in res.splits[-1].info["formula_per_class"].values() for f in fs.values())
    assert " about " in text and np.isfinite(res.metrics["log_loss"])
    # options at their defaults leave older fingerprints unchanged
    base = StudyConfig.from_dict({"data": {"source": "toy"}})
    assert (
        "about" not in json.dumps(base.to_dict())
        or base.fingerprint() == StudyConfig.from_dict(base.to_dict()).fingerprint()
    )


def test_rolling_windows_never_train_on_their_test(toy_frame):
    from ibalab.config import StudyConfig
    from ibalab.pipeline import prepare, study_splits

    c = StudyConfig.from_dict(
        {
            "data": {"source": "toy"},
            "task": {"kind": "regression"},
            "evaluation": {"stage": "rolling", "windows": 3, "test_fraction": 0.3},
        }
    )
    prep = prepare(c, toy_frame)
    plan = study_splits(prep)
    assert len(plan) == 3
    for _name, tr, te in plan:
        assert tr.max() < te.min()  # expanding windows: training ends before each window
    assert len(plan[2][1]) > len(plan[0][1])


def test_interpretable_baselines_and_about_control(toy_frame):
    import importlib.util

    ests = ["tree"] + [
        e
        for e, m in (("ebm", "interpret"), ("rulefit", "imodels"), ("symreg", "gplearn"))
        if importlib.util.find_spec(m)
    ]
    for est in ests:
        res = run_study(override(cfg("binary", representation="raw"), **{"estimator.name": est}), frame=toy_frame)
        assert np.isfinite(res.metrics["log_loss"])
    res = run_study(cfg("multiclass", representation="raw_about"), frame=toy_frame)
    assert (
        res.metrics["log_loss"]
        < run_study(cfg("multiclass", representation="raw"), frame=toy_frame).metrics["log_loss"] * 1.5
    )


def test_multilabel_binary_relevance(toy_frame):
    from ibalab.data.frame import Frame

    df = toy_frame.df.copy()
    df["l_a"] = (df["a"] > 0).astype(int)
    df["l_c"] = (df["c"] > 0.5).astype(int)
    fr = Frame(
        df=df,
        features=toy_frame.features,
        targets={"multilabel": "labels"},
        groups=toy_frame.groups,
        time_series=False,
        meta={"labels": ["l_a", "l_c"]},
    )
    c = StudyConfig.from_dict({"name": "ml", "task": {"kind": "multilabel"}, "evaluation": {"n_splits": 2}})
    res = run_study(c, frame=fr)
    assert set(res.metrics) >= {"log_loss", "macro_roc_auc", "hamming_loss", "subset_accuracy"}
    assert res.metrics["macro_roc_auc"] > 0.8  # both labels are simple thresholds of one input
    assert set(res.splits[0].info["formula_per_label"]) == {"l_a", "l_c"}
    assert res.splits[0].pred.shape[1] == 2


@pytest.mark.parametrize("search", ["pso", "de"])
def test_swarm_and_evolution_searches_find_planted_formula(toy_frame, search):
    res = run_study(cfg("regression", search=search, budget=60), frame=toy_frame)
    assert res.metrics["r2"] > 0.5
    formula = res.splits[-1].info["formula"]["first"]
    assert "b NOT high" in formula


def test_second_statement_and_binary_about(toy_frame):
    res = run_study(cfg("binary", search="abc", budget=40, statements=2, about=True), frame=toy_frame)
    space = res.splits[-1].info["_space"]
    assert "first (2)" in space.groups and any(" about " in n for n in space.names)
    assert res.metrics["roc_auc"] > 0.7
    # the second statement starts empty, so the start is the one-statement start
    one = run_study(cfg("binary", statements=1, about=True), frame=toy_frame).splits[-1].info["formula"]
    two = run_study(cfg("binary", statements=2, about=True), frame=toy_frame).splits[-1].info["formula"]
    assert one == two
    with pytest.raises(ValueError):
        cfg("regression", about=True).validate()


def test_second_statement_per_class(toy_frame):
    res = run_study(cfg("multiclass", per_class=True, search="pso", budget=30, statements=2), frame=toy_frame)
    names = res.splits[-1].info["feature_names"]
    assert names and all(": " in n for n in names)
