#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner.

Writes the winning one-liner to /output/entry.txt (absolute path).
Standard library only; no other file I/O.

The gate requires /output/entry.txt to be UTF-8 text of 1-200 characters,
not only whitespace, so the line is kept short and written with exactly
one trailing newline.
"""

import os

LINE = (
    "I renamed every variable to data2 because grepping for data2 now "
    "returns every variable, which is the most complete search result "
    "I've ever shipped."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
