import numpy as np
import pandas as pd
import pytest

from ibalab.grouping import auto_groups


@pytest.mark.parametrize("method", ["hierarchical", "spectral", "kmeans", "varclus"])
def test_auto_groups_recover_blocks(method):
    rng = np.random.default_rng(1)
    base = rng.normal(size=(500, 3))
    cols = {f"x{b}_{i}": base[:, b] + 0.2 * rng.normal(size=500) for b in range(3) for i in range(3)}
    groups = auto_groups(pd.DataFrame(cols), method, k="auto", k_range=(2, 6), max_group_size=8, seed=0)
    assert sorted(c for g in groups.values() for c in g) == sorted(cols)
    # every recovered group should hold columns of a single latent block
    if method != "varclus":
        assert all(len({c.split("_")[0] for c in g}) == 1 for g in groups.values())
