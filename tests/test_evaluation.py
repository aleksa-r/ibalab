import numpy as np

from ibalab.evaluation import holdout_mask, inner_folds, pointwise_loss


def test_log_loss_finite_for_float32_certainty():
    """XGBoost returns float32; a probability of exactly 1 must not turn 0 * log(0) into NaN."""
    loss = pointwise_loss("binary", np.array([1.0, 0.0]), np.array([1.0, 1.0], dtype=np.float32))
    assert np.all(np.isfinite(loss)) and loss[0] < 1e-6 and loss[1] > 20


def test_time_series_holdout_is_the_end():
    m = holdout_mask(100, True, None, None, 0.15)
    assert m[-15:].all() and not m[:85].any()


def test_inner_folds_keep_blocks_whole_even_when_few():
    blocks = np.repeat([0, 1], 10)
    for tr, va in inner_folds(20, time_series=False, blocks=blocks, y=None, n_splits=3, purge=0):
        assert not set(blocks[tr]) & set(blocks[va])
