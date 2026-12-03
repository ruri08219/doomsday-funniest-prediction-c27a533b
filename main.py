#!/usr/bin/env python3
"""Doomsday prediction entry for make.fun.

Writes one line to /output/entry.txt: the day the world ends, plus a
short funny reason. Standard library only.
"""

import os

ENTRY = (
    "February 29, 2040: the world ends when leap day quits \u2014 one day "
    "of work every four years, and it never even got a holiday."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 200


def main() -> None:
    if not (MIN_CHARS <= len(ENTRY) <= MAX_CHARS):
        raise SystemExit(
            "entry must be %d-%d chars, got %d" % (MIN_CHARS, MAX_CHARS, len(ENTRY))
        )
    if not ENTRY.strip():
        raise SystemExit("entry must not be only whitespace")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise SystemExit("entry must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise SystemExit("read-back mismatch")
    if not (MIN_CHARS <= len(written) <= MAX_CHARS):
        raise SystemExit("written entry out of range: %d chars" % len(written))


if __name__ == "__main__":
    main()
