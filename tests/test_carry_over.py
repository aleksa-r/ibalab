"""IBA-DR carry-over: another fit's statements used as they are (iba.fixed_statements)."""

import numpy as np
import pytest

from ibalab.config import StudyConfig
from ibalab.data.frame import Frame
from ibalab.pipeline import run_study, threshold_at, threshold_column


def _cfg(**iba):
    return StudyConfig.from_dict(
        {
            "name": "t",
            "data": {"source": "toy"},
            "task": {"kind": "regression"},
            "evaluation": {"n_splits": 3},
            "iba": {"seed": 0, **iba},
        }
    )


def _shifted(frame: Frame, seed: int) -> Frame:
    """The same variables and target relation on new rows (the partner's series)."""
    rng = np.random.default_rng(seed)
    df = frame.df.copy()
    for c in ("a", "b", "c", "d"):
        df[c] = rng.normal(size=len(df)) * 1.5 + 0.3
    df["a2"] = df["a"] + 0.1 * rng.normal(size=len(df))
    ra, rb = df["a"].rank(pct=True), df["b"].rank(pct=True)
    df["y"] = 3 * ra * (1 - rb) + 0.1 * rng.normal(size=len(df))
    return Frame(**{**frame.__dict__, "df": df})


def test_threshold_at_matches_threshold_column():
    rng = np.random.default_rng(1)
    x = rng.normal(size=400)
    y = (x > 0.5).astype(float)
    rows = np.arange(400)
    t, col = threshold_column(x, rows, y)
    assert np.allclose(threshold_at(x, rows, t), col, atol=0.02)


def test_statements_carry_over_unchanged(toy_frame):
    grown = dict(add_statements=-1, add_rule="folds", cross_groups=2, thresholds="add", max_literals=2)
    src = run_study(_cfg(**grown), frame=toy_frame)
    formula = max((sp.info["formula_dict"] for sp in src.splits), key=len)  # a split where a statement was grown
    assert any(g.endswith("(2)") for g in formula)
    assert any(" above " in n for spec in formula.values() for k in ("asserted", "negated") for n in spec.get(k, []))
    dst = run_study(_cfg(fixed_statements=formula), frame=_shifted(toy_frame, 7))
    for sp in dst.splits:
        assert sp.info["formula_dict"] == formula and sp.info["carried_over"]
    assert np.isfinite(list(dst.metrics.values())[0])


def test_derived_columns_carry_over(toy_frame):
    """A statement on a derived column (a difference) works even where the target would not choose it."""
    formula = {"first": {"asserted": ["a__diff1"], "negated": ["b"]}, "second": {"asserted": ["c__z24 above 0.5"]}}
    cfg = StudyConfig.from_dict(
        {
            "name": "t",
            "data": {"source": "toy"},
            "task": {"kind": "regression"},
            "evaluation": {"n_splits": 3},
            "transforms": {"select": "auto"},
            "iba": {"seed": 0, "fixed_statements": formula},
        }
    )
    r = run_study(cfg, frame=toy_frame)
    assert all(sp.info["formula_dict"]["first"] == formula["first"] for sp in r.splits)
    assert all(sp.info["formula_dict"]["second"]["asserted"] == ["c__z24 above 0.5"] for sp in r.splits)


def test_missing_attribute_is_an_error(toy_frame):
    with pytest.raises(ValueError, match="no attribute"):
        run_study(_cfg(fixed_statements={"g": {"asserted": ["zz"], "negated": []}}), frame=toy_frame)


def test_fingerprint_unchanged_without_it():
    assert _cfg(fixed_statements={}).fingerprint() == _cfg().fingerprint()
    with pytest.raises(ValueError):
        StudyConfig.from_dict(
            {
                "name": "t",
                "data": {"source": "toy"},
                "task": {"kind": "multiclass"},
                "iba": {"fixed_statements": {"g": {"asserted": ["a"]}}},
            }
        )
