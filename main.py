#!/usr/bin/env python3
"""Santa's Backup Reindeer — one line naming Santa's backup reindeer.
Writes the name to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback
/output/entry.txt). Stdlib only, no network, no reads outside this
repository."""

import os

LINE = (
    "Sub, Santa's backup reindeer \u2014 twenty Christmases on the bench, "
    "still waiting for one foggy night."
)


def main() -> None:
    # The gate requires 1-160 characters of UTF-8 text, not only whitespace.
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars"
    assert LINE.strip(), "line must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
