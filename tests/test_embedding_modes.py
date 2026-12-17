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
