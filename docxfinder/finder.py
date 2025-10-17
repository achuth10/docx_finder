"""
Text finding functionality for docxfinder.

This module provides the DocxFinder class for searching text in .docx documents.
"""

from __future__ import annotations

from typing import List

from docxfinder.core import DocxCore
from docxfinder.models import Match
from docxfinder.utils import (
    iter_all_paragraphs_and_cells,
    get_paragraph_text,
    normalize_text,
)


class DocxFinder(DocxCore):
    """Find text in .docx documents.

    This class provides methods to search for text across paragraphs and tables,
    with support for case-insensitive searching and handling of text split across runs.
    """

    def find(self, query: str, case_sensitive: bool = False) -> List[Match]:
        """Find all occurrences of query text in the document.

        Searches through all paragraphs and table cells, handling text that may
        be split across multiple runs.

        Args:
            query: Text to search for
            case_sensitive: Whether to perform case-sensitive search (default: False)

        Returns:
            List of Match objects representing all occurrences found

        Example:
            >>> finder = DocxFinder("contract.docx")
            >>> matches = finder.find("Governing Law")
            >>> for match in matches:
            ...     print(f"Found at {match.location} {match.index}")
        """
        matches = []
        search_query = query if case_sensitive else normalize_text(query)

        for location_type, index, paragraph in iter_all_paragraphs_and_cells(
            self.document
        ):
            full_text = get_paragraph_text(paragraph)

            # Skip empty paragraphs
            if not full_text.strip():
                continue

            search_text = full_text if case_sensitive else normalize_text(full_text)

            # Find all occurrences in this paragraph
            start = 0
            while True:
                pos = search_text.find(search_query, start)
                if pos == -1:
                    break

                match = Match(
                    location=location_type,
                    index=index,
                    text=full_text,
                    match_start=pos,
                    match_end=pos + len(query),
                )
                matches.append(match)

                start = pos + 1

        return matches

    def find_first(self, query: str, case_sensitive: bool = False) -> Match | None:
        """Find the first occurrence of query text in the document.

        Args:
            query: Text to search for
            case_sensitive: Whether to perform case-sensitive search (default: False)

        Returns:
            First Match object found, or None if no match
        """
        matches = self.find(query, case_sensitive)
        return matches[0] if matches else None

    def count(self, query: str, case_sensitive: bool = False) -> int:
        """Count occurrences of query text in the document.

        Args:
            query: Text to search for
            case_sensitive: Whether to perform case-sensitive search (default: False)

        Returns:
            Number of occurrences found
        """
        return len(self.find(query, case_sensitive))
