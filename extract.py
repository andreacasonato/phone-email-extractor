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


# Find all phone numbers in the text
def extract_phones(text: str) -> list:
    pattern = r"\+?[\d\s\-\.\(\)]{7,20}"

    matches = re.findall(pattern, text)

    # Strip whitespace from each match.
    # This allows leading/trailing spaces to clean them up before returning
    return [match.strip() for match in matches]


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

    emails = extract_emails(text)
    phones = extract_phones(text)

    print(f"\nEmails found: {len(emails)}")
    for email in emails:
        print(f"  {email}")

    print(f"\nPhone numbers found: {len(phones)}")
    for phone in phones:
        print(f"  {phone}")


if __name__ == "__main__":
    main()