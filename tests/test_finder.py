"""
Tests for the DocxFinder class.
"""

from __future__ import annotations

import pytest
from pathlib import Path
from docx import Document
from docx.shared import Pt

from docxfinder import DocxFinder, Match


@pytest.fixture
def sample_doc_path(tmp_path):
    """Create a sample .docx file for testing."""
    doc_path = tmp_path / "test.docx"
    doc = Document()

    # Add paragraphs with various text
    doc.add_paragraph("This is a test document about Governing Law.")
    doc.add_paragraph("The Agreement shall be governed by Delaware law.")
    doc.add_paragraph("Indemnification clauses are important.")
    doc.add_paragraph("DELAWARE is mentioned here in uppercase.")
    doc.add_paragraph("")  # Empty paragraph
    doc.add_paragraph("Multiple governing law mentions: governing law applies.")

    # Add a table with text
    table = doc.add_table(rows=2, cols=2)
    table.rows[0].cells[0].text = "Header 1"
    table.rows[0].cells[1].text = "Header 2"
    table.rows[1].cells[0].text = "Delaware appears in tables too."
    table.rows[1].cells[1].text = "Governing Law"

    doc.save(str(doc_path))
    return doc_path


@pytest.fixture
def multi_run_doc_path(tmp_path):
    """Create a document with text split across runs."""
    doc_path = tmp_path / "multi_run.docx"
    doc = Document()

    para = doc.add_paragraph()
    run1 = para.add_run("This is ")
    run1.bold = True
    run2 = para.add_run("Delaware")
    run2.italic = True
    run3 = para.add_run(" law.")

    doc.save(str(doc_path))
    return doc_path


def test_finder_initialization(sample_doc_path):
    """Test DocxFinder initialization."""
    finder = DocxFinder(sample_doc_path)
    assert finder.file_path == sample_doc_path
    assert finder.document is not None


def test_finder_nonexistent_file():
    """Test that finder raises error for nonexistent file."""
    with pytest.raises(FileNotFoundError):
        DocxFinder("nonexistent.docx")


def test_finder_wrong_extension(tmp_path):
    """Test that finder raises error for non-docx file."""
    txt_path = tmp_path / "test.txt"
    txt_path.write_text("test")

    with pytest.raises(ValueError):
        DocxFinder(txt_path)


def test_find_single_occurrence(sample_doc_path):
    """Test finding a single occurrence."""
    finder = DocxFinder(sample_doc_path)
    matches = finder.find("Indemnification")

    assert len(matches) == 1
    assert matches[0].location == "paragraph"
    assert "Indemnification" in matches[0].text


def test_find_multiple_occurrences(sample_doc_path):
    """Test finding multiple occurrences."""
    finder = DocxFinder(sample_doc_path)
    matches = finder.find("Delaware")

    # Should find "Delaware" and "DELAWARE" (case-insensitive by default)
    assert len(matches) >= 2


def test_find_case_insensitive(sample_doc_path):
    """Test case-insensitive search (default)."""
    finder = DocxFinder(sample_doc_path)
    matches = finder.find("delaware")

    # Should find both "Delaware" and "DELAWARE"
    assert len(matches) >= 2


def test_find_case_sensitive(sample_doc_path):
    """Test case-sensitive search."""
    finder = DocxFinder(sample_doc_path)

    # Find "Delaware" (exact case)
    matches_lower = finder.find("Delaware", case_sensitive=True)
    matches_upper = finder.find("DELAWARE", case_sensitive=True)

    # Should find at least one of each
    assert len(matches_lower) >= 1
    assert len(matches_upper) >= 1


def test_find_in_table(sample_doc_path):
    """Test finding text in table cells."""
    finder = DocxFinder(sample_doc_path)
    matches = finder.find("Governing Law")

    # Should find in both paragraphs and table
    assert len(matches) >= 2

    # Check that at least one match is in a table
    table_matches = [m for m in matches if m.location == "table"]
    assert len(table_matches) >= 1


def test_find_across_runs(multi_run_doc_path):
    """Test finding text split across multiple runs."""
    finder = DocxFinder(multi_run_doc_path)
    matches = finder.find("Delaware")

    # Should find "Delaware" even though it's in a separate run
    assert len(matches) == 1
    assert matches[0].text == "This is Delaware law."


def test_find_no_matches(sample_doc_path):
    """Test search with no matches."""
    finder = DocxFinder(sample_doc_path)
    matches = finder.find("NonexistentText12345")

    assert len(matches) == 0


def test_find_first(sample_doc_path):
    """Test finding first occurrence only."""
    finder = DocxFinder(sample_doc_path)

    # Find first occurrence
    first_match = finder.find_first("governing")
    assert first_match is not None
    assert first_match.location == "paragraph"

    # Test with no matches
    no_match = finder.find_first("NonexistentText")
    assert no_match is None


def test_count(sample_doc_path):
    """Test counting occurrences."""
    finder = DocxFinder(sample_doc_path)

    count = finder.count("governing law")
    assert count >= 2  # At least in paragraph and table


def test_match_positions(sample_doc_path):
    """Test that match positions are correct."""
    finder = DocxFinder(sample_doc_path)
    matches = finder.find("Governing Law")

    for match in matches:
        # Verify that the match positions are correct
        extracted = match.text[match.match_start : match.match_end]
        assert extracted.lower() == "governing law"


def test_match_to_dict(sample_doc_path):
    """Test that Match objects can be converted to dict."""
    finder = DocxFinder(sample_doc_path)
    matches = finder.find("Delaware")

    assert len(matches) > 0
    match_dict = matches[0].to_dict()

    assert isinstance(match_dict, dict)
    assert "location" in match_dict
    assert "index" in match_dict
    assert "text" in match_dict
    assert "match_start" in match_dict
    assert "match_end" in match_dict
