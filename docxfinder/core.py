"""
Core document handling for docxfinder.

This module provides the base functionality for loading and working with .docx files.
"""

from __future__ import annotations

from pathlib import Path
from docx import Document


class DocxCore:
    """Base class for working with .docx documents.

    This class handles document loading and provides common functionality
    for both finding and editing operations.
    """

    def __init__(self, file_path: str | Path):
        """Initialize with a .docx file.

        Args:
            file_path: Path to the .docx file

        Raises:
            FileNotFoundError: If the file does not exist
            ValueError: If the file is not a .docx file
        """
        self.file_path = Path(file_path)

        if not self.file_path.exists():
            raise FileNotFoundError(f"File not found: {self.file_path}")

        if self.file_path.suffix.lower() != ".docx":
            raise ValueError(f"File must be a .docx file: {self.file_path}")

        self.document = Document(str(self.file_path))

    def reload(self) -> None:
        """Reload the document from disk."""
        self.document = Document(str(self.file_path))

    @property
    def paragraph_count(self) -> int:
        """Get the number of paragraphs in the document."""
        return len(self.document.paragraphs)

    @property
    def table_count(self) -> int:
        """Get the number of tables in the document."""
        return len(self.document.tables)
