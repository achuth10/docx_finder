# docxfinder

A Python library for programmatic analysis and editing of `.docx` contracts. Built for AI-driven contract review and agentic manipulation workflows.

## Features

- **Find text** across paragraphs and tables with case-insensitive search
- **Replace text** programmatically while preserving formatting
- Handle text split across multiple runs (Word's internal structure)
- Return structured, JSON-serializable results
- Command-line interface for quick operations
- Strong typing with full type hints
- Comprehensive test coverage

## Installation

### From source

```bash
git clone https://github.com/yourusername/docxfinder.git
cd docxfinder
pip install -e .
```

### Development installation

```bash
pip install -e ".[dev]"
```

## Requirements

- Python 3.10+
- python-docx

## Quick Start

### Python API

#### Finding Text

```python
from docxfinder import DocxFinder

# Create a finder
finder = DocxFinder("contract.docx")

# Find all occurrences (case-insensitive by default)
matches = finder.find("Governing Law")

# Print matches
for match in matches:
    print(f"Found in {match.location} {match.index}: {match.text}")

# Find first occurrence only
first_match = finder.find_first("Indemnification")

# Count occurrences
count = finder.count("Delaware")
print(f"Found {count} occurrences")

# Case-sensitive search
matches = finder.find("Delaware", case_sensitive=True)
```

#### Replacing Text

```python
from docxfinder import DocxEditor

# Create an editor
editor = DocxEditor("contract.docx")

# Replace text (case-insensitive by default, replaces all)
changes = editor.replace("Delaware", "California")

# Save to a new file
editor.save("contract_edited.docx")

# Print changes made
for change in changes:
    print(f"[{change.location} {change.index}] '{change.old}' → '{change.new}'")

# Replace only first occurrence
editor.replace("Indemnification", "Liability", replace_all=False)

# Case-sensitive replacement
editor.replace("Delaware", "California", case_sensitive=True)

# Get all edits made
all_edits = editor.get_edits()
```

### Command-Line Interface

#### Finding Text

```bash
# Basic search
docxfinder find --file contract.docx --query "Governing Law"

# Case-sensitive search
docxfinder find --file contract.docx --query "Delaware" --case-sensitive

# JSON output for machine processing
docxfinder find --file contract.docx --query "Indemnification" --json
```

Example output:

```
Found 2 match(es) for 'Governing Law':

[1] Paragraph 23
    ...This Agreement shall be governed by the laws of California...

[2] Table 0
    ...Governing Law: California...
```

#### Replacing Text

```bash
# Basic replacement
docxfinder edit --file contract.docx --old "Delaware" --new "California" --output contract_edited.docx

# Replace in place (overwrite original)
docxfinder edit --file contract.docx --old "Delaware" --new "California"

# Case-sensitive replacement
docxfinder edit --file contract.docx --old "Delaware" --new "California" --case-sensitive

# JSON output
docxfinder edit --file contract.docx --old "Delaware" --new "California" --output contract_edited.docx --json
```

Example output:

```
Edited 3 occurrence(s):
  [Paragraph 12] 'Delaware' → 'California'
  [Paragraph 45] 'Delaware' → 'California'
  [Table 0] 'Delaware' → 'California'

Saved to: contract_edited.docx
```

## Architecture

### How It Works

**Document Structure**: The library treats `.docx` files as a tree of elements:

- **Paragraphs**: Regular text blocks in the document
- **Tables**: Contains rows, which contain cells, which contain paragraphs

**Run Handling**: In Word's OpenXML format, text within a paragraph is split into "runs" (sequences of text with consistent formatting). The library:

1. Concatenates all runs in a paragraph to get the full text
2. Performs search/replace operations on the full text
3. Rebuilds runs with preserved formatting

**Formatting Preservation**: When replacing text, the library:

- Preserves the formatting of the original text where possible
- Uses the first run's formatting when consolidating multiple runs
- Maintains the document's visual fidelity

### Module Overview

```
docxfinder/
├── __init__.py          # Package exports
├── models.py            # Data classes (Match, Edit)
├── utils.py             # Helper functions
├── core.py              # Base document handling
├── finder.py            # Text search (DocxFinder)
├── editor.py            # Text replacement (DocxEditor)
└── cli.py               # Command-line interface
```

## API Reference

### DocxFinder

```python
class DocxFinder(DocxCore):
    def __init__(self, file_path: str | Path)
    def find(self, query: str, case_sensitive: bool = False) -> List[Match]
    def find_first(self, query: str, case_sensitive: bool = False) -> Match | None
    def count(self, query: str, case_sensitive: bool = False) -> int
```

### DocxEditor

```python
class DocxEditor(DocxCore):
    def __init__(self, file_path: str | Path)
    def replace(
        self,
        old_text: str,
        new_text: str,
        case_sensitive: bool = False,
        replace_all: bool = True
    ) -> List[Edit]
    def get_edits(self) -> List[Edit]
    def save(self, output_path: str | Path) -> None
    def save_as(self, output_path: str | Path) -> None
```

### Match

```python
@dataclass
class Match:
    location: str        # 'paragraph' or 'table'
    index: int          # Sequential index
    text: str           # Full text context
    match_start: int    # Start position in text
    match_end: int      # End position in text

    def to_dict(self) -> dict[str, Any]
```

### Edit

```python
@dataclass
class Edit:
    old: str            # Original text
    new: str            # Replacement text
    location: str       # 'paragraph' or 'table'
    index: int          # Sequential index

    def to_dict(self) -> dict[str, Any]
```

## Testing

Run the test suite:

```bash
pytest
```

Run with coverage:

```bash
pytest --cov=docxfinder --cov-report=html
```

## Use Cases

### Contract Review

```python
from docxfinder import DocxFinder

finder = DocxFinder("contract.docx")

# Check for problematic clauses
issues = finder.find("unlimited liability")
if issues:
    print(f"Warning: Found {len(issues)} unlimited liability clauses")
```

### Automated Standardization

```python
from docxfinder import DocxEditor

editor = DocxEditor("contract.docx")

# Standardize jurisdiction
editor.replace("State of Delaware", "State of California")
editor.replace("Delaware law", "California law")

editor.save("contract_standardized.docx")
```

### Batch Processing

```python
from pathlib import Path
from docxfinder import DocxEditor

contracts = Path("contracts/").glob("*.docx")

for contract in contracts:
    editor = DocxEditor(contract)
    changes = editor.replace("Company A", "Company B")
    if changes:
        editor.save(f"updated/{contract.name}")
```

## Future Enhancements

- Semantic search using embeddings
- DocxRuleEngine for lint/playbook validation
- HTML diff output for visual comparison
- Support for more complex replacements (regex, etc.)
- Track detailed formatting changes

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

MIT License - see LICENSE file for details

## Author

Your Name <your.email@example.com>

## Acknowledgments

Built with [python-docx](https://python-docx.readthedocs.io/)
