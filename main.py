#!/usr/bin/env python3
"""Warm Shoes, Eye Contact.

Entry for the make.fun one-line competition:
"The Funniest One-Line Excuse for Being Late Because Your Cat Sat on
Your Shoes".

The program writes exactly one line of UTF-8 text to
``/output/entry.txt`` (falling back to a local ``entry.txt`` when the
output directory is not available, e.g. during a local test run).
"""

from pathlib import Path

# The excuse itself. A cat, a pair of warm shoes, unbroken eye
# contact, and an appeal process that was never going to succeed.
ENTRY = (
    "I was ready on time, but my cat sat on my warm shoes, held eye contact, "
    "and rejected every appeal; the meeting was apparently optional."
)

MIN_LENGTH = 1
MAX_LENGTH = 159


def validate(text: str) -> str:
    """Return ``text`` unchanged if it satisfies the entry rules."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        raise ValueError(
            f"entry must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(text)}"
        )
    # Round-trip through UTF-8 so encoding problems surface here,
    # not in the sealed scorer.
    text.encode("utf-8").decode("utf-8")
    return text


def output_path() -> Path:
    """Prefer the competition output directory when it exists."""
    competition_dir = Path("/output")
    if competition_dir.is_dir():
        return competition_dir / "entry.txt"
    return Path(__file__).resolve().parent / "entry.txt"


def main() -> None:
    text = validate(ENTRY)
    destination = output_path()
    destination.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
