"""
Data models for docxfinder.

This module defines the core data structures used throughout the library.
"""

from __future__ import annotations

from dataclasses import dataclass, asdict
from typing import Any


@dataclass
class Match:
    """Represents a text match found in a document.

    Attributes:
        location: Type of location ('paragraph' or 'table')
        index: Index of the paragraph or table cell
        text: Full text context where match was found
        match_start: Start position of match in text
        match_end: End position of match in text
    """

    location: str
    index: int
    text: str
    match_start: int
    match_end: int

    def to_dict(self) -> dict[str, Any]:
        """Convert Match to dictionary for JSON serialization."""
        return asdict(self)


@dataclass
class Edit:
    """Represents a text edit/replacement made in a document.

    Attributes:
        old: Original text that was replaced
        new: New text that replaced the old text
        location: Type of location ('paragraph' or 'table')
        index: Index of the paragraph or table cell where edit occurred
    """

    old: str
    new: str
    location: str
    index: int

    def to_dict(self) -> dict[str, Any]:
        """Convert Edit to dictionary for JSON serialization."""
        return asdict(self)
