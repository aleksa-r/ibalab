"""E38's embedding forms: class prototypes, several modes as separate groups, and predicates split into groups."""

import numpy as np
import pytest

from ibalab.config import StudyConfig
from ibalab.embeddings import EmbeddingPredicates


def test_class_prototypes_name_their_class():
    rng = np.random.default_rng(0)
    E = np.vstack([rng.normal(0, 1, (60, 8)) + 3, rng.normal(0, 1, (60, 8)) - 3])
    y = np.array(["a"] * 60 + ["b"] * 60)
    ep = EmbeddingPredicates("class_prototype", 4, "binary", 0)
    P = ep.fit_transform(E, y)
    assert P.shape == (120, 4) and ep.names_ == ["like_a_1", "like_a_2", "like_b_1", "like_b_2"]
    assert P[:60, :2].mean() > P[:60, 2:].mean()


def test_mode_list_and_group_size_validate():
    base = {"name": "t", "data": {"source": "toy"}, "task": {"kind": "binary"}}
    StudyConfig.from_dict({**base, "embeddings": {"mode": "probe+class_prototype", "group_size": 8}})
    with pytest.raises(ValueError):
        StudyConfig.from_dict({**base, "embeddings": {"mode": "probe+nonsense"}})
    a = StudyConfig.from_dict(base).fingerprint()
    assert a == StudyConfig.from_dict({**base, "embeddings": {"group_size": 0}}).fingerprint()


def test_tuned_probe_keeps_blocks_whole():
    """Rows of a block share their target and a fingerprint in the embedding: shuffled folds let the probe recognise
    the block, folds of whole blocks do not."""
    rng = np.random.default_rng(0)
    blocks = np.repeat(np.arange(30), 20)
    y = rng.normal(size=30)[blocks]
    E = rng.normal(size=(30, 60))[blocks] + rng.normal(0, 0.05, (600, 60))
    tuned = EmbeddingPredicates("probe", 4, "regression", 0, probe="tuned", blocks=blocks).fit(E, y)
    fixed = EmbeddingPredicates("probe", 4, "regression", 0).fit(E, y)

    def r(ep):
        return np.corrcoef(ep._train_scores[:, 0], y)[0, 1]

    assert r(fixed) > 0.95 and r(tuned) < 0.6


def test_tuned_probe_classes_and_fingerprint():
    rng = np.random.default_rng(0)
    y = np.array(["a", "b", "c"] * 50)
    E = rng.normal(size=(150, 10)) + 3 * (y[:, None] == np.array(["a", "b", "c"])).astype(float) @ np.eye(3, 10)
    ep = EmbeddingPredicates("probe", 4, "multiclass", 0, probe="tuned")
    P = ep.fit_transform(E, y)
    assert ep.names_ == ["probe_a", "probe_b", "probe_c"] and P.shape == (150, 3) and ep.transform(E).shape == (150, 3)
    assert (np.array(["a", "b", "c"])[ep._train_scores.argmax(1)] == y).mean() > 0.8
    base = {"name": "t", "data": {"source": "toy"}, "task": {"kind": "binary"}}
    same = StudyConfig.from_dict({**base, "embeddings": {"probe": "fixed"}}).fingerprint()
    assert StudyConfig.from_dict(base).fingerprint() == same
    assert StudyConfig.from_dict({**base, "embeddings": {"probe": "tuned"}}).fingerprint() != same
    with pytest.raises(ValueError):
        StudyConfig.from_dict({**base, "embeddings": {"probe": "nonsense"}})
