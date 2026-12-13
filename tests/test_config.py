import pytest

from ibalab.config import StudyConfig, override


def test_roundtrip_and_fingerprint():
    cfg = StudyConfig.from_dict({"name": "a", "data": {"source": "occupancy"}, "task": {"kind": "binary"}})
    again = StudyConfig.from_dict(cfg.to_dict())
    assert again.fingerprint() == cfg.fingerprint()
    assert override(cfg, **{"iba.init": "random"}).fingerprint() != cfg.fingerprint()


def test_rejects_unknown_options():
    with pytest.raises(ValueError):
        StudyConfig.from_dict({"iba": {"init": "magic"}})
    with pytest.raises(KeyError):
        StudyConfig.from_dict({"iba": {"colour": 1}})
