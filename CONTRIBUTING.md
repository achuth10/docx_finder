# Contributing to docxfinder

Thank you for your interest in contributing to docxfinder! This document provides guidelines and instructions for contributing.

## Development Setup

1. Clone the repository:

```bash
git clone https://github.com/yourusername/docxfinder.git
cd docxfinder
```

2. Create a virtual environment:

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install in development mode with dev dependencies:

```bash
pip install -e ".[dev]"
```

Or using requirements files:

```bash
pip install -r requirements.txt -r requirements-dev.txt
```

## Running Tests

Run the full test suite:

```bash
pytest
```

Run with coverage:

```bash
pytest --cov=docxfinder --cov-report=html
```

Run specific test file:

```bash
pytest tests/test_finder.py
```

## Code Style

This project follows PEP 8 guidelines. We use:

- **black** for code formatting
- **flake8** for linting
- **mypy** for type checking

Run code formatting:

```bash
black docxfinder tests
```

Run linter:

```bash
flake8 docxfinder tests
```

Run type checker:

```bash
mypy docxfinder
```

## Making Changes

1. Create a new branch for your feature or bugfix:

```bash
git checkout -b feature/your-feature-name
```

2. Make your changes, following these guidelines:

   - Write clear, descriptive commit messages
   - Add tests for new features
   - Update documentation as needed
   - Ensure all tests pass
   - Follow the existing code style

3. Run tests and linters before committing:

```bash
pytest
black docxfinder tests
flake8 docxfinder tests
mypy docxfinder
```

4. Push your branch and create a pull request:

```bash
git push origin feature/your-feature-name
```

## Pull Request Process

1. Ensure your PR description clearly describes the problem and solution
2. Include any relevant issue numbers
3. Update the README.md if needed
4. Make sure all tests pass
5. Request review from maintainers

## Adding New Features

When adding new features:

1. Add comprehensive tests in `tests/`
2. Update docstrings with clear descriptions and examples
3. Add usage examples to `examples/` if appropriate
4. Update README.md with new functionality
5. Ensure type hints are included for all public APIs

## Reporting Bugs

When reporting bugs, please include:

1. Python version
2. docxfinder version
3. Operating system
4. Minimal code example that reproduces the issue
5. Expected behavior vs actual behavior
6. Any error messages or stack traces

## Suggesting Enhancements

Enhancement suggestions are welcome! Please include:

1. Clear description of the enhancement
2. Use cases and benefits
3. Potential implementation approach (if you have one)
4. Any potential drawbacks or concerns

## Code of Conduct

- Be respectful and inclusive
- Welcome newcomers and help them learn
- Focus on constructive feedback
- Maintain a positive and collaborative environment

## Questions?

If you have questions about contributing, feel free to:

- Open an issue with the "question" label
- Reach out to the maintainers

Thank you for contributing to docxfinder!
