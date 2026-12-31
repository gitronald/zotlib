"""Zotlib - Extract and format bibliographic data from Zotero databases."""

from importlib.metadata import PackageNotFoundError
from importlib.metadata import version as _metadata_version

from zotlib.database import ZoteroDatabase
from zotlib.extractors import (
    extract_collections,
    extract_creators,
    extract_cv_items,
    extract_items,
    extract_libraries,
)
from zotlib.formatters.apa import format_apa_reference, format_cv_as_apa


def _read_version() -> str:
    """The installed version, or `0+unknown` when the package has no metadata."""
    try:
        return _metadata_version("zotlib")
    except PackageNotFoundError:
        return "0+unknown"


__version__ = _read_version()

__all__ = [
    "ZoteroDatabase",
    "extract_items",
    "extract_creators",
    "extract_collections",
    "extract_libraries",
    "extract_cv_items",
    "format_apa_reference",
    "format_cv_as_apa",
]
