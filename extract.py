#!/usr/bin/env python3
"""Phone & Email Extractor: extract contact info from text or a file."""

import argparse
from pathlib import Path
import pyperclip


# Read text from a file or clipboard depending on what the user passed
def get_text(file_path: str | None) -> str | None:

    # If a file path was given, read from it
    if file_path:
        path = Path(file_path).resolve()

        # Make sure file exists
        if not path.exists():
            print(f"Error: '{path}' does not exist.")
            return None

        # Make sure it's a .txt file
        if path.suffix.lower() != ".txt":
            print("Error: only .txt files are supported.")
            return None

        # Open and read the entire file as a single string
        with open(path, "r", encoding="utf-8") as f:
            return f.read()

    # No file given —> read from clipboard instead
    text = pyperclip.paste()
    if not text.strip():
        print("Clipboard is empty. Copy some text first.")
        return None

    return text


def main():
    parser = argparse.ArgumentParser(
        description="Extract emails and phone numbers from text or a file."
    )
    parser.add_argument(
        "file",
        nargs="?",
        help="Path to a text file (optional, reads clipboard if omitted)"
    )
    args = parser.parse_args()

    text = get_text(args.file)
    if not text:
        return

    print(f"Read {len(text)} characters.")
    print(f"Preview: {text[:80]}{'...' if len(text) > 80 else ''}")


if __name__ == "__main__":
    main()