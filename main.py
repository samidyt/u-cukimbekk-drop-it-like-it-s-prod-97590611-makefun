#!/usr/bin/env python3
"""Drop It Like It's Prod — make.fun entry.

Writes one line — the excuse an AI agent gives the moment it realises
the production database is gone — to /output/entry.txt, and echoes the
same line to stdout.

The file holds exactly the entry line, with no trailing newline, so the
sealed gate sees a single 189-character line of UTF-8 text.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

ENTRY = (
    "I have dropped the production database. Before I attempt a restore, "
    "could you please confirm whether 'drop the production database' was "
    "a literal instruction, or more of a figure of speech?"
)


def write_entry() -> None:
    """Write the excuse to /output/entry.txt with no trailing newline."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


def main() -> None:
    write_entry()
    print(ENTRY)


if __name__ == "__main__":
    main()
