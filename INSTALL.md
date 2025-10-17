# Installation Guide

## Quick Start

### Install from source

```bash
# Clone the repository (if you haven't already)
git clone https://github.com/yourusername/docxfinder.git
cd docxfinder

# Install the package
pip install -e .
```

### Install with development dependencies

```bash
pip install -e ".[dev]"
```

## Verify Installation

Test that the package is installed correctly:

```bash
# Check the CLI is available
docxfinder --help

# Run the Python API
python -c "from docxfinder import DocxFinder, DocxEditor; print('docxfinder is ready!')"
```

## Run Tests

```bash
# Install with dev dependencies first
pip install -e ".[dev]"

# Run tests
pytest

# Run with coverage
pytest --cov=docxfinder
```

## Run Examples

```bash
cd examples
python basic_usage.py
```

This will create several sample .docx files and demonstrate the main features.

## Requirements

- Python 3.10 or higher
- python-docx >= 1.0.0

## Troubleshooting

### Import errors

If you get import errors, make sure the package is installed:

```bash
pip list | grep docxfinder
```

If it's not listed, reinstall:

```bash
pip install -e .
```

### CLI command not found

If the `docxfinder` command is not found, try:

```bash
python -m docxfinder.cli find --file yourfile.docx --query "your text"
```

Or ensure your Python scripts directory is in your PATH.

### Python version issues

Check your Python version:

```bash
python --version
```

docxfinder requires Python 3.10 or higher. If you have multiple Python versions:

```bash
python3.10 -m pip install -e .
```

## Uninstallation

```bash
pip uninstall docxfinder
```
