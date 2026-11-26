#!/usr/bin/env python3
"""Fix Human Sleep: Funniest Patch Note.

Writes a single line of patch notes announcing that human sleep has
been fixed to /output/entry.txt (UTF-8, no network at run time).

Python 3.13 standard library only.
"""

import os
import sys

ENTRY = (
    "Fixed: humans no longer wake at 3 a.m. to relive "
    "that embarrassing thing from 2014."
)


def output_path(argv):
    """Resolve where entry.txt goes.

    --out <path> wins, then $MAKEFUN_OUTPUT_DIR/entry.txt (for private
    local verification), then the competition default /output/entry.txt.
    """
    if "--out" in argv:
        idx = argv.index("--out")
        if idx + 1 < len(argv):
            return argv[idx + 1]
    private_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if private_dir:
        return os.path.join(private_dir, "entry.txt")
    return "/output/entry.txt"


def main():
    # Gate assertions: exactly one line, 1-159 characters, non-empty.
    assert isinstance(ENTRY, str) and ENTRY.strip(), "entry must be non-empty"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert 1 <= len(ENTRY) <= 159, "entry must be 1-159 characters"
    assert ENTRY == ENTRY.strip(), "entry must not have leading/trailing space"
    path = output_path(sys.argv[1:])
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
