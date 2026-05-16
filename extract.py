#!/usr/bin/env python3
"""Phone & Email Extractor: extract contact info from text or a file."""

import argparse
import re
from pathlib import Path
import pyperclip


def get_text(file_path: str | None) -> str | None:
    if file_path:
        path = Path(file_path).resolve()
        if not path.exists():
            print(f"Error: '{path}' does not exist.")
            return None
        if path.suffix.lower() != ".txt":
            print("Error: only .txt files are supported.")
            return None
        with open(path, "r", encoding="utf-8") as f:
            return f.read()

    text = pyperclip.paste()
    if not text.strip():
        print("Clipboard is empty. Copy some text first.")
        return None
    return text


def extract_emails(text: str) -> list:
    pattern = r"[\w\.-]+@[\w\.-]+\.[a-z]{2,}"
    return re.findall(pattern, text, re.IGNORECASE)


def extract_phones(text: str) -> list:
    pattern = r"\+?[\d\s\-\.\(\)]{7,20}"
    matches = re.findall(pattern, text)
    return [match.strip() for match in matches]


# Remove duplicates and sort results
def deduplicate(items: list) -> list:
    # set() removes duplicates, sorted() puts them in alphabetical order
    # list() converts the set back into a list so we can loop over it
    return sorted(list(set(items)))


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