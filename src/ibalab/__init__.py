"""ibalab: interpretable models from Interpolative Boolean Algebra formulas over groups of variables.

Typical use::

    from ibalab import StudyConfig, run_study

    cfg = StudyConfig.from_dict({"data": {"source": "occupancy"}, "task": {"kind": "binary"},
                                 "iba": {"init": "correlation", "search": "abc"}})
    result = run_study(cfg)
    print(result.metrics)
    print(result.splits[-1].info["formula"])
"""

from .config import StudyConfig, override
from .data import SOURCES, Frame, load
from .pipeline import prepare, run_split, run_study

__version__ = "0.1.0"
__all__ = ["StudyConfig", "override", "Frame", "SOURCES", "load", "prepare", "run_split", "run_study"]
