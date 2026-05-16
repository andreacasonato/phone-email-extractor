#!/usr/bin/env python3
"""Phone & Email Extractor: extract contact info from text or a file."""

import argparse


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

    if args.file:
        print(f"Will read from file: {args.file}")
    else:
        print("No file given, will read from clipboard.")


if __name__ == "__main__":
    main()