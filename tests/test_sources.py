import numpy as np
import pandas as pd
import pytest

from ibalab.data.sources import (
    BEIJING_SITES,
    SKAB_FILES,
    SMD_MACHINES,
    SOURCES,
    _ett_frame,
    skab_files,
)


def test_skab_subsets_partition_the_experiments():
    parts = [skab_files(s) for s in ("valve1", "valve2", "other")]
    assert [len(p) for p in parts] == [16, 4, 14]
    assert sum(parts, []) == SKAB_FILES == skab_files("all")
    with pytest.raises(ValueError):
        skab_files("valve3")


def test_matched_pair_lists():
    assert len(SMD_MACHINES) == 28 and SMD_MACHINES[0] == "machine-1-1" and len(set(SMD_MACHINES)) == 28
    assert len(BEIJING_SITES) == 12 and BEIJING_SITES[0] == "Aotizhongxin"
    assert {"ett", "ett2", "ettm", "smd", "beijing", "skab"} <= set(SOURCES)


def _raw_ett(freq: str, n: int) -> pd.DataFrame:
    idx = pd.date_range("2016-07-01", periods=n, freq=freq)
    rng = np.random.default_rng(0)
    cols = ["HUFL", "HULL", "MUFL", "MULL", "LUFL", "LULL"]
    df = pd.DataFrame(rng.normal(size=(n, 6)), index=idx, columns=cols)
    df["OT"] = np.arange(n, dtype=float)  # rises by one per row, so the change over h rows is h
    return df


def test_ett_frame_horizon_in_hours_for_hourly_and_15_minute_data():
    hourly = _ett_frame(_raw_ett("1h", 100), horizon_hours=6, station="ETTh1")
    quarter = _ett_frame(_raw_ett("15min", 100), horizon_hours=6, station="ETTm1", steps_per_hour=4)
    assert hourly.label_span == 6 and quarter.label_span == 24
    assert len(hourly.df) == 94 and len(quarter.df) == 76
    assert np.allclose(hourly.df["OT_change"], 6) and np.allclose(quarter.df["OT_change"], 24)
    assert hourly.features == quarter.features and hourly.groups == quarter.groups
    # the calendar attributes see the quarter hours
    assert quarter.df["hour_sin"].nunique() > hourly.df["hour_sin"].nunique() // 2
