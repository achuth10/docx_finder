"""
Utility functions for docxfinder.

This module provides helper functions for text normalization, document iteration,
and formatting preservation.
"""

from __future__ import annotations

from typing import Iterator, Tuple
from docx.document import Document
from docx.text.paragraph import Paragraph


def normalize_text(text: str) -> str:
    """Normalize text for case-insensitive comparison.

    Args:
        text: Text to normalize

    Returns:
        Normalized (lowercase) text
    """
    return text.lower()


def get_paragraph_text(paragraph: Paragraph) -> str:
    """Get the full text from a paragraph by concatenating all runs.

    Args:
        paragraph: Paragraph object

    Returns:
        Full text content of the paragraph
    """
    return "".join(run.text for run in paragraph.runs)


def iter_all_paragraphs_and_cells(
    doc: Document,
) -> Iterator[Tuple[str, int, Paragraph]]:
    """Iterate over all paragraphs and table cells in a document.

    This provides a unified way to traverse all text-containing elements in a document,
    yielding both regular paragraphs and paragraphs within table cells.

    Args:
        doc: Document object to iterate over

    Yields:
        Tuple of (location_type, index, paragraph) where:
            - location_type is 'paragraph' or 'table'
            - index is the sequential index of the element
            - paragraph is the Paragraph object
    """
    # Track indices separately for paragraphs and tables
    para_index = 0
    table_index = 0

    # We need to iterate in document order, interleaving paragraphs and tables
    # Get all block-level elements (paragraphs and tables) in order
    for element in doc.element.body:
        # Check if it's a paragraph
        if element.tag.endswith("p"):
            # Find corresponding paragraph object
            for para in doc.paragraphs:
                if para._element == element:
                    yield ("paragraph", para_index, para)
                    para_index += 1
                    break
        # Check if it's a table
        elif element.tag.endswith("tbl"):
            # Find corresponding table object
            for table in doc.tables:
                if table._element == element:
                    # Iterate through all cells in the table
                    for row in table.rows:
                        for cell in row.cells:
                            for para in cell.paragraphs:
                                yield ("table", table_index, para)
                    table_index += 1
                    break


def copy_run_formatting(source_run, target_run) -> None:
    """Copy formatting properties from source run to target run.

    Args:
        source_run: Run to copy formatting from
        target_run: Run to apply formatting to
    """
    # Copy font properties
    target_run.bold = source_run.bold
    target_run.italic = source_run.italic
    target_run.underline = source_run.underline
    target_run.font.size = source_run.font.size
    target_run.font.name = source_run.font.name
    target_run.font.color.rgb = source_run.font.color.rgb

    # Copy style
    if source_run.style:
        target_run.style = source_run.style


def find_text_in_runs(
    paragraph: Paragraph, query: str, case_sensitive: bool = False
) -> list[int]:
    """Find all occurrences of query text in a paragraph's runs.

    This handles text that may be split across multiple runs.

    Args:
        paragraph: Paragraph to search in
        query: Text to search for
        case_sensitive: Whether to perform case-sensitive search

    Returns:
        List of character positions where matches start in the full paragraph text
    """
    full_text = get_paragraph_text(paragraph)
    search_text = full_text if case_sensitive else normalize_text(full_text)
    search_query = query if case_sensitive else normalize_text(query)

    positions = []
    start = 0
    while True:
        pos = search_text.find(search_query, start)
        if pos == -1:
            break
        positions.append(pos)
        start = pos + 1

    return positions


def replace_text_in_paragraph(
    paragraph: Paragraph,
    old_text: str,
    new_text: str,
    case_sensitive: bool = False,
    replace_all: bool = True,
) -> int:
    """Replace text in a paragraph, preserving formatting where possible.

    Args:
        paragraph: Paragraph to modify
        old_text: Text to find and replace
        new_text: Replacement text
        case_sensitive: Whether to perform case-sensitive replacement
        replace_all: Whether to replace all occurrences or just the first

    Returns:
        Number of replacements made
    """
    full_text = get_paragraph_text(paragraph)
    search_text = full_text if case_sensitive else normalize_text(full_text)
    search_query = old_text if case_sensitive else normalize_text(old_text)

    # Find all occurrences
    positions = []
    start = 0
    while True:
        pos = search_text.find(search_query, start)
        if pos == -1:
            break
        positions.append(pos)
        if not replace_all:
            break
        start = pos + 1

    if not positions:
        return 0

    # Build new text with replacements
    result = full_text
    offset = 0
    for pos in positions:
        adjusted_pos = pos + offset
        result = (
            result[:adjusted_pos] + new_text + result[adjusted_pos + len(old_text) :]
        )
        offset += len(new_text) - len(old_text)

    # Clear existing runs and create a new one with the replaced text
    # Preserve formatting from the first run if available
    first_run_format = None
    if paragraph.runs:
        first_run_format = paragraph.runs[0]

    # Clear all runs
    for run in paragraph.runs[:]:
        run._element.getparent().remove(run._element)

    # Add new run with replaced text
    new_run = paragraph.add_run(result)

    # Copy formatting from first run if it existed
    if first_run_format:
        copy_run_formatting(first_run_format, new_run)

    return len(positions)
