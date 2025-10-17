"""
Command-line interface for docxfinder.

This module provides the CLI for finding and editing text in .docx documents.
"""

from __future__ import annotations

import argparse
import json
import sys

from docxfinder.finder import DocxFinder
from docxfinder.editor import DocxEditor


def cmd_find(args: argparse.Namespace) -> int:
    """Handle the 'find' command.

    Args:
        args: Parsed command-line arguments

    Returns:
        Exit code (0 for success, 1 for error)
    """
    try:
        finder = DocxFinder(args.file)
        matches = finder.find(args.query, case_sensitive=args.case_sensitive)

        if args.json:
            # Output JSON format
            output = [match.to_dict() for match in matches]
            print(json.dumps(output, indent=2))
        else:
            # Output human-readable format
            if not matches:
                print(f"No matches found for '{args.query}'")
                return 0

            print(f"Found {len(matches)} match(es) for '{args.query}':\n")

            for i, match in enumerate(matches, 1):
                location_desc = f"{match.location.capitalize()} {match.index}"

                # Show context around the match
                context_start = max(0, match.match_start - 40)
                context_end = min(len(match.text), match.match_end + 40)

                prefix = "..." if context_start > 0 else ""
                suffix = "..." if context_end < len(match.text) else ""

                context = match.text[context_start:context_end]

                print(f"[{i}] {location_desc}")
                print(f"    {prefix}{context}{suffix}")
                print()

        return 0

    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1


def cmd_edit(args: argparse.Namespace) -> int:
    """Handle the 'edit' command.

    Args:
        args: Parsed command-line arguments

    Returns:
        Exit code (0 for success, 1 for error)
    """
    try:
        editor = DocxEditor(args.file)

        # Perform replacement
        edits = editor.replace(
            args.old, args.new, case_sensitive=args.case_sensitive, replace_all=True
        )

        # Save to output file
        output_path = args.output if args.output else args.file
        editor.save(output_path)

        if args.json:
            # Output JSON format
            output = [edit.to_dict() for edit in edits]
            print(json.dumps(output, indent=2))
        else:
            # Output human-readable format
            if not edits:
                print(f"No occurrences of '{args.old}' found")
                return 0

            print(f"Edited {len(edits)} occurrence(s):")

            for edit in edits:
                location_desc = f"{edit.location.capitalize()} {edit.index}"
                print(f"  [{location_desc}] '{edit.old}' → '{edit.new}'")

            print(f"\nSaved to: {output_path}")

        return 0

    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1


def main() -> int:
    """Main entry point for the CLI.

    Returns:
        Exit code
    """
    parser = argparse.ArgumentParser(
        prog="docxfinder", description="Find and edit text in .docx documents"
    )

    subparsers = parser.add_subparsers(dest="command", help="Command to execute")

    # Find command
    find_parser = subparsers.add_parser("find", help="Find text in a .docx document")
    find_parser.add_argument("--file", required=True, help="Path to the .docx file")
    find_parser.add_argument("--query", required=True, help="Text to search for")
    find_parser.add_argument(
        "--case-sensitive", action="store_true", help="Perform case-sensitive search"
    )
    find_parser.add_argument(
        "--json", action="store_true", help="Output results in JSON format"
    )
    find_parser.add_argument(
        "--semantic",
        action="store_true",
        help="Use semantic search (stub for future implementation)",
    )

    # Edit command
    edit_parser = subparsers.add_parser("edit", help="Replace text in a .docx document")
    edit_parser.add_argument("--file", required=True, help="Path to the .docx file")
    edit_parser.add_argument("--old", required=True, help="Text to find and replace")
    edit_parser.add_argument("--new", required=True, help="Replacement text")
    edit_parser.add_argument(
        "--output", help="Output file path (default: overwrite input file)"
    )
    edit_parser.add_argument(
        "--case-sensitive",
        action="store_true",
        help="Perform case-sensitive replacement",
    )
    edit_parser.add_argument(
        "--json", action="store_true", help="Output results in JSON format"
    )

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return 1

    if args.command == "find":
        if args.semantic:
            print("Warning: --semantic flag is not yet implemented", file=sys.stderr)
        return cmd_find(args)
    elif args.command == "edit":
        return cmd_edit(args)
    else:
        parser.print_help()
        return 1


if __name__ == "__main__":
    sys.exit(main())
