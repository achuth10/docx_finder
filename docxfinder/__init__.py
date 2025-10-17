"""
docxfinder: A Python library for programmatic analysis and editing of .docx contracts.

This library provides tools for finding and replacing text in Microsoft Word documents,
with support for both paragraphs and table cells.
"""

from __future__ import annotations

from docxfinder.finder import DocxFinder
from docxfinder.editor import DocxEditor
from docxfinder.models import Match, Edit

__version__ = "0.1.0"
__all__ = ["DocxFinder", "DocxEditor", "Match", "Edit"]
