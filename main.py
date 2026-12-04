#!/usr/bin/env python3
"""Doomsday prediction entry: the Sun dumps Earth on Valentine's Day.

Writes a single line to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output/entry.txt). The line is 86 characters / 16 words, inside the
bounty's gate of 1-200 characters of UTF-8 text.

February 14 is Valentine's Day, so the date and the joke are one idea: the
day for breakups is the day the Sun ends things with Earth.
"""

import os

LINE = "February 14, 2028: the Sun dumps Earth on Valentine's Day \u2014 it found a younger planet."


def main():
    assert 1 <= len(LINE) <= 200, "entry line must be 1-200 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
