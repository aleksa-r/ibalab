"""The C-MAPSS jet engines, on made-up files in NASA's format."""

import numpy as np
import pandas as pd
import pytest

from ibalab.config import StudyConfig
from ibalab.data.sources import CMAPSS, _cmapss_frame
from ibalab.pipeline import prepare, run_study, study_splits


def engine_files(n_train=16, n_test=8, seed=0):
    rng = np.random.default_rng(seed)

    def record(engine, life, stop):
        t = np.arange(1, stop + 1)
        wear = np.exp((t - life) / 30.0)
        S = np.tile(np.linspace(1, 24, len(CMAPSS)), (stop, 1))  # constant columns, as in the real files
        for j, sign in ((6, 1), (9, -1), (13, 1), (20, -1)):
            S[:, j] += sign * wear + 0.2 * rng.normal(size=stop)
        return np.column_stack([np.full(stop, engine), t, S])

    life = rng.integers(130, 260, n_train + n_test)
    train = pd.DataFrame(np.vstack([record(i + 1, life[i], life[i]) for i in range(n_train)]))
    stop = [int(life[n_train + i] * f) for i, f in enumerate(rng.uniform(0.3, 0.98, n_test))]
    test = pd.DataFrame(np.vstack([record(i + 1, life[n_train + i], stop[i]) for i in range(n_test)]))
    return train, test, life[n_train:] - np.array(stop)


@pytest.fixture(scope="module")
def frame():
    return _cmapss_frame(*engine_files(), "FD001", 125).check()


def test_target_blocks_and_official_test_rows(frame):
    y, test = frame.df["left"].to_numpy(), frame.fixed_test["official test engines"]
    left = engine_files()[2]
    assert np.array_equal(y[test], np.minimum(left, 125))  # one row per test engine, in order
    assert test.sum() == 8 and np.nanmax(y) == 125
    train = np.char.startswith(frame.blocks.astype(str), "train")
    assert np.isfinite(y[train]).all() and not test[train].any()
    assert np.isnan(y[~train & ~test]).all()  # earlier flights of test engines carry no target
    assert all(y[frame.blocks == f"train {i}"][-1] == 0 for i in range(1, 17))


def test_no_engine_is_split_and_test_engines_never_train(frame):
    cfg = StudyConfig.from_dict({"data": {"source": "cmapss"}, "evaluation": {"n_splits": 4}})
    prep = prepare(cfg, frame)
    for _, tr, te in study_splits(prep):
        assert not set(frame.blocks[tr]) & set(frame.blocks[te])
        assert all(b.startswith("train") for b in np.concatenate([frame.blocks[tr], frame.blocks[te]]))
    cfg.evaluation.stage = "confirmation"
    [(_, tr, te)] = study_splits(prepare(cfg, frame))
    assert len(te) == 8 and all(b.startswith("train") for b in frame.blocks[tr])


def test_cox_on_the_statements_predicts_flights_left(frame):
    cfg = StudyConfig.from_dict(
        {
            "data": {"source": "cmapss"},
            "estimator": {"family": "cox", "params": {"horizon": 125}},
            "evaluation": {"stage": "confirmation", "extra_metrics": ["concordance"]},
        }
    )
    r = run_study(cfg, frame)
    assert r.metrics["concordance"] > 0.75 and r.predictions["pred"].between(0, 125).all()
