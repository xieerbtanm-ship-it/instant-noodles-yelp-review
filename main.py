#!/usr/bin/env python3
"""Write a one-line Yelp review from instant noodles to /output/entry.txt."""

from pathlib import Path

ENTRY = "★☆☆☆☆ Third packet this week, boiled at 2:14 a.m. in Tuesday's unwashed mug while your 9 a.m. essay sits blank: I soften in three minutes; your excuses apparently need all night."
OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 199


def validate(text: str) -> None:
    """Validate the entry against the bounty constraints, with clear errors."""
    if not isinstance(text, str):
        raise TypeError(f"entry must be str, got {type(text).__name__}")
    if not text.strip():
        raise ValueError("entry is blank: a non-empty one-liner is required")
    if "\n" in text or "\r" in text:
        raise ValueError("entry contains a newline: it must be exactly one line")
    if text[0].isspace() or text[-1].isspace():
        raise ValueError("entry has leading/trailing whitespace: trim it before writing")
    length = len(text)
    if length > MAX_CHARS:
        raise ValueError(f"entry is {length} chars, {length - MAX_CHARS} over the {MAX_CHARS}-char limit")
    if length < 1:
        raise ValueError("entry is empty: at least 1 character is required")
    # Ensure it round-trips as UTF-8 without loss
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry does not round-trip cleanly as UTF-8")


def main() -> None:
    validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    if written != ENTRY:
        raise RuntimeError("verification failed: file content does not match entry")
    print(f"Wrote {len(ENTRY)} characters to {OUTPUT_PATH}")
    print(written)


if __name__ == "__main__":
    main()
