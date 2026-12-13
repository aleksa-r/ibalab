"""Datasets: every source returns a :class:`Frame` with features, targets, groups and metadata."""

from .frame import Frame
from .sources import SOURCES, load

__all__ = ["Frame", "SOURCES", "load"]
