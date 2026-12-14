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


def test_rejects_values_that_would_be_ignored():
    for bad in ({"evaluation": {"protocol": "cv"}}, {"iba": {"tnorm": "lukasiewicz"}}, {"iba": {"scaler": "z"}}):
        with pytest.raises(ValueError):
            StudyConfig.from_dict(bad)


def test_transform_of_reads_only_written_suffixes():
    from ibalab.features import transform_of

    assert transform_of("T__z24") == "zscore" and transform_of("T__diff1") == "diff" and transform_of("T__log") == "log"
    assert transform_of("torso__acc__x_mean") == "raw" and transform_of("x__std") == "raw"
