"""Attribute shapes (E29): "x above t" soft steps at learned cut points and a heavier-tailed "x about v"."""

import numpy as np
import pytest

from ibalab.config import StudyConfig
from ibalab.pipeline import _best_split, cut_points, run_study, threshold_at, threshold_columns


def cfg(kind, **iba):
    return StudyConfig.from_dict(
        {
            "name": "t",
            "data": {"source": "toy"},
            "task": {"kind": kind},
            "evaluation": {"n_splits": 3},
            "iba": {"seed": 0, **iba},
        }
    )


def test_best_split_finds_the_step():
    rng = np.random.default_rng(0)
    x = rng.uniform(0, 10, 2000)
    y = (x > 3.7).astype(float)
    t, share = _best_split(x, y, 10)
    assert abs(t - 3.7) < 0.3 and abs(share - 0.37) < 0.03


@pytest.mark.parametrize("mode", ["add", "replace"])
def test_threshold_attributes_enter_formulas(toy_frame, mode):
    r = run_study(cfg("binary", thresholds=mode, max_literals=2), frame=toy_frame)
    names = r.splits[0].info["_space"].names
    above = [n for n in names if " above " in n]
    cuts = [float(n.rsplit(" above ", 1)[1]) for n in above]
    assert cuts and all(t == float(f"{t:.3g}") for t in cuts)  # the cut point in the text is the one computed
    P = r.splits[0].info["_space"].P
    assert P.min() >= 0.01 - 1e-12 and P.max() <= 0.99 + 1e-12
    members = {i for m in r.splits[0].info["_space"].members for i in m}
    high = [i for i, n in enumerate(names) if " above " not in n and i in members]
    assert (len(high) > 0) == (mode == "add")  # "replace" leaves no "x high" in any group
    assert np.isfinite(r.metrics["log_loss"])


def test_threshold_text_and_negation(toy_frame):
    r = run_study(cfg("regression", thresholds="replace", max_literals=2), frame=toy_frame)
    text = " ".join(" ".join(s.info["formula"].values()) for s in r.splits)
    assert " above " in text and " high" not in text


def test_thresholds_per_class(toy_frame):
    r = run_study(cfg("multiclass", per_class=True, thresholds="add", max_literals=2), frame=toy_frame)
    assert np.isfinite(r.metrics["log_loss"])
    with pytest.raises(ValueError, match="per_class"):
        cfg("multiclass", thresholds="add")


def test_cauchy_about_has_heavier_tails(toy_frame):
    kw = dict(per_class=True, about=True, link="log", max_literals=2)
    g = run_study(cfg("multiclass", **kw), frame=toy_frame)
    c = run_study(cfg("multiclass", about_shape="cauchy", **kw), frame=toy_frame)
    Pg, Pc = g.splits[0].info["_spaces"], c.splits[0].info["_spaces"]
    cls = next(iter(Pg))
    ab = [i for i, n in enumerate(Pg[cls].names) if " about " in n]
    # the same centre and spread: far from v (Gaussian membership <= 0.05) the Cauchy one is higher
    g_ab, c_ab = Pg[cls].P[:, ab], Pc[cls].P[:, ab]
    tail = g_ab <= 0.05
    assert tail.any() and np.all(c_ab[tail] >= g_ab[tail] - 1e-12) and (c_ab[tail] > g_ab[tail]).mean() > 0.5
    assert cfg("binary", about_shape="cauchy").fingerprint() != cfg("binary").fingerprint()
    with pytest.raises(ValueError, match="about_shape"):
        cfg("binary", about_shape="laplace")


def test_cut_points_find_every_step_best_first():
    x = np.random.default_rng(0).uniform(0, 10, 4000)
    y = 5.0 * (x > 3) + 2.0 * (x > 7)
    cuts = cut_points(x, y, 3, 20)
    assert abs(cuts[0] - 3) < 0.3 and abs(cuts[1] - 7) < 0.3
    assert cuts[0] == _best_split(x, y, 20)[0]  # the first cut is the single best split
    assert cut_points(x, np.ones(4000), 3, 20) == []


def test_rounding_to_the_spread_keeps_a_cut_inside_a_narrow_range():
    rng = np.random.default_rng(0)
    x = 2388.1 + 0.07 * rng.normal(size=2000)
    y = (x > 2388.15).astype(float)
    rows = np.arange(2000)
    [(digits, flat)] = threshold_columns(x, rows, y, 1, "digits")
    [(spread, step)] = threshold_columns(x, rows, y, 1, "spread")
    assert digits == "2390" and np.ptp(flat) < 1e-6  # above every row: the attribute is constant
    assert abs(float(spread) - 2388.15) < 0.02 and np.ptp(step) > 0.9
    assert np.array_equal(step, threshold_at(x, rows, float(spread)))  # the text says what is computed


def test_several_cuts_and_about_levels_in_a_study(toy_frame):
    kw = dict(thresholds="add", max_literals=2)
    r = run_study(cfg("regression", cuts=3, cut_rounding="spread", about_levels=3, **kw), frame=toy_frame)
    space = r.splits[0].info["_space"]
    a = [n for n in space.names if n.startswith("a ")]
    assert sum(" above " in n for n in a) == 3 and 2 <= sum(" about " in n for n in a) <= 3
    assert space.P.min() >= 0.01 - 1e-12 and space.P.max() <= 0.99 + 1e-12
    assert sorted(i for m in space.members for i in m) == list(range(len(space.names)))


@pytest.mark.parametrize(
    "kind, iba",
    [("binary", {"about_levels": 3}), ("regression", {"cuts": 0}), ("regression", {"cuts": 2, "fold_safe": True})],
)
def test_wrong_attribute_options_are_refused(kind, iba):
    with pytest.raises(ValueError):
        cfg(kind, **iba)
