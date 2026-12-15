"""Datasets: every source returns a :class:`Frame` with features, targets, groups and metadata."""

from .frame import Frame, encode_categoricals
from .sources import SOURCES, load

__all__ = ["Frame", "SOURCES", "encode_categoricals", "load"]
