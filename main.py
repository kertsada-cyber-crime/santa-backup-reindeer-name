#!/usr/bin/env python3
"""Entry generator for the 'Santa's Backup Reindeer' one-line naming task.

The program produces a single line that names Santa's backup reindeer
and stores it in entry.txt inside the output directory picked through
the MAKEFUN_OUTPUT_DIR environment variable (defaulting to /output).
It relies on the standard library alone and never touches the network
or any file outside this repository and the output folder.
"""

import os
from pathlib import Path

NAME_LINE = (
    "Sub, Santa's backup reindeer \u2014 twenty Christmases on the bench, "
    "still waiting for one foggy night."
)

FALLBACK_OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"
MIN_LENGTH = 1
MAX_LENGTH = 160


def validate_line(candidate: str) -> str:
    """Check a candidate line against the entry gate, then hand it back.

    A valid entry must carry real text rather than only whitespace,
    and its length has to sit inside the 1-160 character window.
    """
    if not candidate.strip():
        raise ValueError("entry line must contain non-whitespace text")
    size = len(candidate)
    if size < MIN_LENGTH or size > MAX_LENGTH:
        raise ValueError(f"entry line is {size} chars, outside 1-160")
    return candidate


def write_line(text: str, directory: str) -> Path:
    """Create the output folder when missing, then save text as entry.txt."""
    folder = Path(directory)
    folder.mkdir(parents=True, exist_ok=True)
    destination = folder / ENTRY_FILENAME
    with destination.open("w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return destination


def main() -> None:
    checked = validate_line(NAME_LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or FALLBACK_OUTPUT_DIR
    saved = write_line(checked, output_dir)
    assert saved.is_file() and saved.read_text(encoding="utf-8") == checked


if __name__ == "__main__":
    main()
