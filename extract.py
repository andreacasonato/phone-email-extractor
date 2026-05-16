#!/usr/bin/env python3
"""
Phone & Email Extractor: extract contact info from text or a file.

Usage:
    python3 extract.py
    python3 extract.py <file.txt>

Output is saved to results.txt in the same folder.
"""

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


def deduplicate(items: list) -> list:
    return sorted(list(set(items)))


# Write results to a .txt file
def save_results(emails: list, phones: list, output_path: Path) -> None:
    # "w" = write mode: creates the file if missing, overwrites if it exists
    with open(output_path, "w", encoding="utf-8") as f:
        f.write("EMAILS\n")
        f.write("------\n")
        if emails:
            for email in emails:
                f.write(f"{email}\n")
        else:
            f.write("None found.\n")

        f.write("\nPHONE NUMBERS\n")
        f.write("-------------\n")
        if phones:
            for phone in phones:
                f.write(f"{phone}\n")
        else:
            f.write("None found.\n")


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

    emails = deduplicate(extract_emails(text))
    phones = deduplicate(extract_phones(text))

    if not emails and not phones:
        print("No emails or phone numbers found.")
        return

    # Print to terminal
    print(f"\nEmails found: {len(emails)}")
    for email in emails:
        print(f"  {email}")

    print(f"\nPhone numbers found: {len(phones)}")
    for phone in phones:
        print(f"  {phone}")

    # Save to results.txt next to the script
    output_path = Path(__file__).parent / "results.txt"
    save_results(emails, phones, output_path)
    print(f"\nSaved to {output_path}")


if __name__ == "__main__":
    main()