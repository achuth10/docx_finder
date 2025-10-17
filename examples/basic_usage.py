"""
Basic usage examples for docxfinder.

This script demonstrates how to use the docxfinder library to find and edit text
in .docx documents.
"""

from docxfinder import DocxFinder, DocxEditor
from docx import Document


def create_sample_document(filename: str = "sample_contract.docx"):
    """Create a sample contract document for demonstration."""
    doc = Document()

    # Add title
    doc.add_heading("Sample Contract Agreement", 0)

    # Add paragraphs
    doc.add_paragraph(
        "This Agreement is entered into as of January 1, 2024, by and between "
        "Party A and Party B."
    )

    doc.add_paragraph(
        "1. Governing Law: This Agreement shall be governed by the laws of Delaware."
    )

    doc.add_paragraph(
        "2. Indemnification: Each party agrees to indemnify the other party "
        "against all claims arising from this Agreement."
    )

    doc.add_paragraph(
        "3. Jurisdiction: Any disputes shall be resolved in the courts of Delaware."
    )

    # Add a table
    table = doc.add_table(rows=3, cols=2)
    table.style = "Light Grid Accent 1"

    # Headers
    table.rows[0].cells[0].text = "Term"
    table.rows[0].cells[1].text = "Description"

    # Data
    table.rows[1].cells[0].text = "Governing Law"
    table.rows[1].cells[1].text = "Delaware"

    table.rows[2].cells[0].text = "Effective Date"
    table.rows[2].cells[1].text = "January 1, 2024"

    doc.save(filename)
    print(f"Created sample document: {filename}")


def example_find_text():
    """Example: Finding text in a document."""
    print("\n" + "=" * 60)
    print("EXAMPLE 1: Finding Text")
    print("=" * 60)

    # Create a sample document
    create_sample_document()

    # Find text
    finder = DocxFinder("sample_contract.docx")

    # Find all occurrences of "Delaware"
    matches = finder.find("Delaware")
    print(f"\nFound {len(matches)} occurrence(s) of 'Delaware':")
    for i, match in enumerate(matches, 1):
        print(f"\n  Match {i}:")
        print(f"    Location: {match.location} (index {match.index})")
        print(f"    Context: {match.text[:100]}...")

    # Find "Governing Law"
    matches = finder.find("Governing Law")
    print(f"\nFound {len(matches)} occurrence(s) of 'Governing Law'")

    # Count occurrences
    count = finder.count("indemnif")  # Case-insensitive
    print(f"\nFound {count} occurrence(s) containing 'indemnif'")


def example_replace_text():
    """Example: Replacing text in a document."""
    print("\n" + "=" * 60)
    print("EXAMPLE 2: Replacing Text")
    print("=" * 60)

    # Create a sample document
    create_sample_document("contract_to_edit.docx")

    # Replace text
    editor = DocxEditor("contract_to_edit.docx")

    # Replace "Delaware" with "California"
    edits = editor.replace("Delaware", "California")

    print(f"\nMade {len(edits)} replacement(s):")
    for i, edit in enumerate(edits, 1):
        print(f"  {i}. [{edit.location} {edit.index}] '{edit.old}' → '{edit.new}'")

    # Save to new file
    editor.save("contract_edited.docx")
    print(f"\nSaved edited document to: contract_edited.docx")

    # Verify the changes
    finder = DocxFinder("contract_edited.docx")
    california_count = finder.count("California")
    delaware_count = finder.count("Delaware")

    print(f"\nVerification:")
    print(f"  'California' occurrences: {california_count}")
    print(f"  'Delaware' occurrences: {delaware_count}")


def example_multiple_replacements():
    """Example: Making multiple replacements in sequence."""
    print("\n" + "=" * 60)
    print("EXAMPLE 3: Multiple Replacements")
    print("=" * 60)

    # Create a sample document
    create_sample_document("multi_edit_contract.docx")

    # Make multiple replacements
    editor = DocxEditor("multi_edit_contract.docx")

    # First replacement
    edits1 = editor.replace("Delaware", "California")
    print(f"\nReplacement 1: Changed {len(edits1)} occurrence(s) of 'Delaware'")

    # Second replacement
    edits2 = editor.replace("Party A", "Acme Corporation")
    print(f"Replacement 2: Changed {len(edits2)} occurrence(s) of 'Party A'")

    # Third replacement
    edits3 = editor.replace("Party B", "Beta Industries")
    print(f"Replacement 3: Changed {len(edits3)} occurrence(s) of 'Party B'")

    # Get all edits
    all_edits = editor.get_edits()
    print(f"\nTotal edits made: {len(all_edits)}")

    # Save
    editor.save("contract_multi_edited.docx")
    print(f"Saved to: contract_multi_edited.docx")


def example_case_sensitive():
    """Example: Case-sensitive vs case-insensitive operations."""
    print("\n" + "=" * 60)
    print("EXAMPLE 4: Case Sensitivity")
    print("=" * 60)

    # Create document with mixed case
    doc = Document()
    doc.add_paragraph("Delaware is a state.")
    doc.add_paragraph("DELAWARE is also a state.")
    doc.add_paragraph("delaware is still a state.")
    doc.save("case_test.docx")

    # Case-insensitive search (default)
    finder = DocxFinder("case_test.docx")
    matches_insensitive = finder.find("delaware", case_sensitive=False)
    print(
        f"\nCase-insensitive search for 'delaware': {len(matches_insensitive)} matches"
    )

    # Case-sensitive search
    matches_sensitive = finder.find("Delaware", case_sensitive=True)
    print(f"Case-sensitive search for 'Delaware': {len(matches_sensitive)} matches")

    # Case-insensitive replacement
    editor = DocxEditor("case_test.docx")
    edits = editor.replace("delaware", "California", case_sensitive=False)
    print(f"\nCase-insensitive replacement: {len(edits)} changes made")

    editor.save("case_test_edited.docx")
    print(f"Saved to: case_test_edited.docx")


if __name__ == "__main__":
    print("docxfinder - Basic Usage Examples")
    print("=" * 60)

    # Run examples
    example_find_text()
    example_replace_text()
    example_multiple_replacements()
    example_case_sensitive()

    print("\n" + "=" * 60)
    print("Examples completed!")
    print("=" * 60)
    print("\nGenerated files:")
    print("  - sample_contract.docx")
    print("  - contract_to_edit.docx")
    print("  - contract_edited.docx")
    print("  - multi_edit_contract.docx")
    print("  - contract_multi_edited.docx")
    print("  - case_test.docx")
    print("  - case_test_edited.docx")
