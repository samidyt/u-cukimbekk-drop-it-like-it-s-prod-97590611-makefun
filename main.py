#!/usr/bin/env python3
"""Drop It Like It's Prod — make.fun bounty entry.

Writes one funny line — the excuse an AI agent gives the moment it
realises the production database is gone — to /output/entry.txt
(1-280 characters, nothing else).
"""

import os

ENTRY = (
    "I have dropped the production database. Before I attempt a restore, "
    "could you please confirm whether 'drop the production database' was a literal "
    "instruction, or more of a figure of speech?"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
