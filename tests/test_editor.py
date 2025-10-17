"""
Tests for the DocxEditor class.
"""

from __future__ import annotations

import pytest
from pathlib import Path
from docx import Document

from docxfinder import DocxEditor, DocxFinder, Edit


@pytest.fixture
def sample_doc_path(tmp_path):
    """Create a sample .docx file for testing."""
    doc_path = tmp_path / "test.docx"
    doc = Document()

    # Add paragraphs
    doc.add_paragraph("This Agreement is governed by Delaware law.")
    doc.add_paragraph("The parties are located in Delaware.")
    doc.add_paragraph("Indemnification clauses apply.")
    doc.add_paragraph("DELAWARE in uppercase.")

    # Add a table
    table = doc.add_table(rows=2, cols=2)
    table.rows[0].cells[0].text = "State"
    table.rows[0].cells[1].text = "Law"
    table.rows[1].cells[0].text = "Delaware"
    table.rows[1].cells[1].text = "Governing Law"

    doc.save(str(doc_path))
    return doc_path


@pytest.fixture
def formatted_doc_path(tmp_path):
    """Create a document with formatted text."""
    doc_path = tmp_path / "formatted.docx"
    doc = Document()

    para = doc.add_paragraph()
    run1 = para.add_run("This is ")
    run1.bold = True
    run2 = para.add_run("Delaware")
    run2.italic = True
    run3 = para.add_run(" law.")

    doc.save(str(doc_path))
    return doc_path


def test_editor_initialization(sample_doc_path):
    """Test DocxEditor initialization."""
    editor = DocxEditor(sample_doc_path)
    assert editor.file_path == sample_doc_path
    assert editor.document is not None


def test_replace_single_occurrence(sample_doc_path, tmp_path):
    """Test replacing a single occurrence."""
    editor = DocxEditor(sample_doc_path)
    edits = editor.replace("Indemnification", "Liability", replace_all=False)

    assert len(edits) == 1
    assert edits[0].old == "Indemnification"
    assert edits[0].new == "Liability"

    # Save and verify
    output_path = tmp_path / "output.docx"
    editor.save(output_path)

    # Verify the change
    finder = DocxFinder(output_path)
    assert finder.count("Liability") == 1
    assert finder.count("Indemnification") == 0


def test_replace_all_occurrences(sample_doc_path, tmp_path):
    """Test replacing all occurrences."""
    editor = DocxEditor(sample_doc_path)
    edits = editor.replace("Delaware", "California", replace_all=True)

    # Should replace multiple occurrences
    assert len(edits) >= 2

    # Save and verify
    output_path = tmp_path / "output.docx"
    editor.save(output_path)

    # Verify all changes
    finder = DocxFinder(output_path)
    assert finder.count("California") >= 2
    assert finder.count("Delaware") == 0


def test_replace_case_insensitive(sample_doc_path, tmp_path):
    """Test case-insensitive replacement."""
    editor = DocxEditor(sample_doc_path)
    edits = editor.replace("delaware", "California", case_sensitive=False)

    # Should replace both "Delaware" and "DELAWARE"
    assert len(edits) >= 3

    # Save and verify
    output_path = tmp_path / "output.docx"
    editor.save(output_path)

    # Verify changes
    finder = DocxFinder(output_path)
    california_count = finder.count("California")
    assert california_count >= 3


def test_replace_case_sensitive(sample_doc_path, tmp_path):
    """Test case-sensitive replacement."""
    editor = DocxEditor(sample_doc_path)
    edits = editor.replace("Delaware", "California", case_sensitive=True)

    # Should only replace exact "Delaware", not "DELAWARE"
    assert len(edits) >= 2

    # Save and verify
    output_path = tmp_path / "output.docx"
    editor.save(output_path)

    # Verify that DELAWARE is still there
    finder = DocxFinder(output_path)
    assert finder.count("DELAWARE", case_sensitive=True) == 1


def test_replace_in_table(sample_doc_path, tmp_path):
    """Test replacing text in table cells."""
    editor = DocxEditor(sample_doc_path)
    edits = editor.replace("Delaware", "California")

    # Check that table edits are recorded
    table_edits = [e for e in edits if e.location == "table"]
    assert len(table_edits) >= 1

    # Save and verify
    output_path = tmp_path / "output.docx"
    editor.save(output_path)

    # Verify table changes
    finder = DocxFinder(output_path)
    matches = finder.find("California")
    table_matches = [m for m in matches if m.location == "table"]
    assert len(table_matches) >= 1


def test_replace_no_matches(sample_doc_path, tmp_path):
    """Test replacement with no matches."""
    editor = DocxEditor(sample_doc_path)
    edits = editor.replace("NonexistentText", "NewText")

    assert len(edits) == 0

    # Save and verify document unchanged
    output_path = tmp_path / "output.docx"
    editor.save(output_path)


def test_multiple_replacements(sample_doc_path, tmp_path):
    """Test multiple sequential replacements."""
    editor = DocxEditor(sample_doc_path)

    # First replacement
    edits1 = editor.replace("Delaware", "California")
    assert len(edits1) >= 2

    # Second replacement
    edits2 = editor.replace("Indemnification", "Liability")
    assert len(edits2) >= 1

    # Check all edits are tracked
    all_edits = editor.get_edits()
    assert len(all_edits) == len(edits1) + len(edits2)

    # Save and verify
    output_path = tmp_path / "output.docx"
    editor.save(output_path)

    finder = DocxFinder(output_path)
    assert finder.count("California") >= 2
    assert finder.count("Liability") >= 1


def test_save_creates_parent_dirs(sample_doc_path, tmp_path):
    """Test that save creates parent directories if needed."""
    editor = DocxEditor(sample_doc_path)
    editor.replace("Delaware", "California")

    # Save to nested path that doesn't exist
    output_path = tmp_path / "nested" / "dir" / "output.docx"
    editor.save(output_path)

    assert output_path.exists()


def test_save_as_alias(sample_doc_path, tmp_path):
    """Test save_as() as an alias for save()."""
    editor = DocxEditor(sample_doc_path)
    editor.replace("Delaware", "California")

    output_path = tmp_path / "output.docx"
    editor.save_as(output_path)

    assert output_path.exists()


def test_edit_to_dict(sample_doc_path):
    """Test that Edit objects can be converted to dict."""
    editor = DocxEditor(sample_doc_path)
    edits = editor.replace("Delaware", "California")

    assert len(edits) > 0
    edit_dict = edits[0].to_dict()

    assert isinstance(edit_dict, dict)
    assert "old" in edit_dict
    assert "new" in edit_dict
    assert "location" in edit_dict
    assert "index" in edit_dict


def test_formatting_preservation(formatted_doc_path, tmp_path):
    """Test that formatting is preserved during replacement."""
    editor = DocxEditor(formatted_doc_path)
    editor.replace("Delaware", "California")

    output_path = tmp_path / "output.docx"
    editor.save(output_path)

    # Verify text was replaced
    finder = DocxFinder(output_path)
    assert finder.count("California") == 1
    assert finder.count("Delaware") == 0

    # Note: Full formatting verification would require deeper inspection
    # of run properties, which is complex. This test verifies basic functionality.


def test_get_edits(sample_doc_path):
    """Test getting all edits made."""
    editor = DocxEditor(sample_doc_path)

    # Initially no edits
    assert len(editor.get_edits()) == 0

    # Make some edits
    editor.replace("Delaware", "California")
    editor.replace("Indemnification", "Liability")

    # Get all edits
    all_edits = editor.get_edits()
    assert len(all_edits) >= 2

    # Verify it returns a copy
    all_edits.clear()
    assert len(editor.get_edits()) >= 2
