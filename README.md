# Phone & Email Extractor

Extracts phone numbers and email addresses from a block of text or a .txt file. Results are saved to `results.txt`.

## Setup

```bash
pip3 install pyperclip
```

## Usage

```bash
python3 extract.py              # reads from clipboard
python3 extract.py <file.txt>   # reads from a file
```

## Example

```bash
python3 extract.py contacts.txt
```

Output in terminal:
```
Emails found: 2
  john.doe@example.com
  support@company.com

Phone numbers found: 2
  +00 123 456 7890
  (222) 555-0100

Saved to results.txt
```

## Notes

- Duplicates are removed automatically
- Results are saved to `results.txt` in the project folder
- `results.txt` is excluded from this repo
