#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest.

Writes a single original excuse for being late to work to /output/entry.txt.
Python 3.13 standard library only; no network, no external files.
"""

import os

ENTRY = (
    "Sorry I'm late \u2014 I held the lift for a man with a wedding cake, "
    "he held it for a brass band, and I joined a parade."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
