"""E32 (statement pairs) and E33 (fold-safe cut points)."""

import numpy as np

from ibalab.config import LATER_IBA_DEFAULTS, StudyConfig
from ibalab.formula import PredicateSpace, _literal_text
from ibalab.pipeline import threshold_column
from ibalab.sparse import statement_pairs


def _cfg(**iba):
    return StudyConfig.from_dict({"name": "t", "data": {"source": "toy"}, "task": {"kind": "regression"},
                                  "evaluation": {"n_splits": 3}, "iba": {"seed": 0, **iba}})


def test_defaults_keep_fingerprints():
    assert LATER_IBA_DEFAULTS["statement_pairs"] is False and LATER_IBA_DEFAULTS["fold_safe"] is False
    assert _cfg(statement_pairs=False, fold_safe=False).fingerprint() == _cfg().fingerprint()
    assert _cfg(statement_pairs=True).fingerprint() != _cfg().fingerprint()


def test_statement_pairs_widen_the_space():
    rng = np.random.default_rng(0)
    P = rng.uniform(0.01, 0.99, size=(50, 4))
    space = PredicateSpace(P, ["a", "b", "c", "d"], ["g1", "g2"], [[0, 1], [2, 3]], None)
    sol = (frozenset({(0, True), (1, False)}), frozenset({(0, True)}))
    out, cands, weights, _ = statement_pairs(space, sol, "product")
    assert out.P.shape == (50, 6) and out.names[4] == "[a high AND b NOT high]" and out.names[5] == "[c high]"
    assert weights == {4: 2, 5: 1}
    names = {c[2] for c in cands}
    assert names == {"g1 & g2", "g1 & NOT g2", "g2 & NOT g1"}
    a_not_b = [c for c in cands if c[2] == "g1 & NOT g2"][0]
    assert a_not_b[0] == [0, 1, 5] and (2, False) in a_not_b[1]
    assert np.allclose(out.P[:, 4], P[:, 0] * (1 - P[:, 1]))
    assert _literal_text("[c high]", False) == "NOT [c high]"


def test_threshold_column_matches_rows_it_was_cut_on():
    rng = np.random.default_rng(1)
    x = rng.normal(size=400)
    y = (x > 0.5).astype(float)
    t_all, col = threshold_column(x, np.arange(400), y)
    t_half, _ = threshold_column(x, np.arange(200), y[:200])
    assert abs(t_all - 0.5) < 0.2 and abs(t_half - 0.5) < 0.3
    assert col.min() >= 0.01 and col.max() <= 0.99


def test_end_to_end_with_pairs_and_fold_safe(toy_frame):
    from ibalab.pipeline import run_study

    r = run_study(_cfg(add_statements=-1, add_rule="folds", statement_pairs=True, thresholds="add", fold_safe=True,
                       max_literals=2), frame=toy_frame)
    assert np.isfinite(list(r.metrics.values())[0])
