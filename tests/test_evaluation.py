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


def test_reports_skip_results_of_old_configurations(tmp_path):
    """A result file whose configuration is no longer the spec's (changed or removed) is never reported."""
    import json

    from ibalab.experiments import expand, load_results

    spec = {
        "name": "T",
        "stage": "development",
        "datasets": [
            {
                "id": "occ",
                "data": {"source": "occupancy"},
                "task": {"kind": "binary"},
                "variants": {"a": {}, "b": {"iba.max_literals": 3}},
            }
        ],
    }
    out = tmp_path / "T" / "development" / "occ"
    out.mkdir(parents=True)
    studies = dict(expand(spec))
    (out / "a.json").write_text(json.dumps({"id": "occ/a", "fingerprint": studies["occ/a"].fingerprint()}))
    (out / "b.json").write_text(json.dumps({"id": "occ/b", "fingerprint": "old"}))
    (out / "c.json").write_text(json.dumps({"id": "occ/c", "fingerprint": "gone"}))
    assert [r["id"] for r in load_results(spec, tmp_path)] == ["occ/a"]
