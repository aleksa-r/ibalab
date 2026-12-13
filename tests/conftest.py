import numpy as np
import pandas as pd
import pytest

from ibalab.data.frame import Frame


@pytest.fixture
def toy_frame() -> Frame:
    """Small synthetic time series where y depends on 'a high AND b NOT high'."""
    rng = np.random.default_rng(0)
    n = 600
    df = pd.DataFrame(
        {"a": rng.normal(size=n), "b": rng.normal(size=n), "c": rng.normal(size=n), "d": rng.normal(size=n)}
    )
    df["a2"] = df["a"] + 0.1 * rng.normal(size=n)
    ra, rb = df["a"].rank(pct=True), df["b"].rank(pct=True)
    df["y"] = 3 * ra * (1 - rb) + 0.1 * rng.normal(size=n)
    df["y_bin"] = (df["y"] > df["y"].median()).astype(float)
    df["y_cls"] = np.where(ra > 0.66, "hi", np.where(ra < 0.33, "lo", "mid"))
    return Frame(
        df=df,
        features=["a", "a2", "b", "c", "d"],
        targets={"regression": "y", "binary": "y_bin", "multiclass": "y_cls"},
        groups={"first": ["a", "a2", "b"], "second": ["c", "d"]},
        meta={"title": "toy"},
    )
