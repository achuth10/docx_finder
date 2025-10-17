"""
Text editing functionality for docxfinder.

This module provides the DocxEditor class for replacing text in .docx documents.
"""

from __future__ import annotations

from pathlib import Path
from typing import List

from docxfinder.core import DocxCore
from docxfinder.models import Edit
from docxfinder.utils import (
    iter_all_paragraphs_and_cells,
    get_paragraph_text,
    replace_text_in_paragraph,
)


class DocxEditor(DocxCore):
    """Edit and replace text in .docx documents.

    This class provides methods to replace text across paragraphs and tables,
    with support for case-insensitive replacement and formatting preservation.
    """

    def __init__(self, file_path: str | Path):
        """Initialize the editor with a .docx file.

        Args:
            file_path: Path to the .docx file
        """
        super().__init__(file_path)
        self._edits: List[Edit] = []

    def replace(
        self,
        old_text: str,
        new_text: str,
        case_sensitive: bool = False,
        replace_all: bool = True,
    ) -> List[Edit]:
        """Replace text in the document.

        Replaces occurrences of old_text with new_text across all paragraphs
        and table cells, preserving formatting where possible.

        Args:
            old_text: Text to find and replace
            new_text: Replacement text
            case_sensitive: Whether to perform case-sensitive replacement (default: False)
            replace_all: Whether to replace all occurrences or just the first (default: True)

        Returns:
            List of Edit objects describing all replacements made

        Example:
            >>> editor = DocxEditor("contract.docx")
            >>> edits = editor.replace("Delaware", "California")
            >>> editor.save("contract_edited.docx")
            >>> print(f"Made {len(edits)} replacements")
        """
        edits = []
        total_replaced = 0

        for location_type, index, paragraph in iter_all_paragraphs_and_cells(
            self.document
        ):
            # Skip empty paragraphs
            full_text = get_paragraph_text(paragraph)
            if not full_text.strip():
                continue

            # Perform replacement
            num_replaced = replace_text_in_paragraph(
                paragraph,
                old_text,
                new_text,
                case_sensitive=case_sensitive,
                replace_all=replace_all
                and total_replaced == 0,  # Only replace all in first para if not global
            )

            if num_replaced > 0:
                edit = Edit(
                    old=old_text, new=new_text, location=location_type, index=index
                )
                edits.append(edit)
                total_replaced += num_replaced

                # If not replace_all, stop after first replacement
                if not replace_all:
                    break

        self._edits.extend(edits)
        return edits

    def get_edits(self) -> List[Edit]:
        """Get all edits made so far.

        Returns:
            List of all Edit objects from previous replace() calls
        """
        return self._edits.copy()

    def save(self, output_path: str | Path) -> None:
        """Save the modified document to a file.

        Args:
            output_path: Path where the modified document should be saved

        Example:
            >>> editor = DocxEditor("contract.docx")
            >>> editor.replace("Delaware", "California")
            >>> editor.save("contract_edited.docx")
        """
        output_path = Path(output_path)

        # Ensure parent directory exists
        output_path.parent.mkdir(parents=True, exist_ok=True)

        # Save the document
        self.document.save(str(output_path))

    def save_as(self, output_path: str | Path) -> None:
        """Alias for save() method.

        Args:
            output_path: Path where the modified document should be saved
        """
        self.save(output_path)
