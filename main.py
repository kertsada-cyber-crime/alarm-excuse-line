#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You.

Writes one excuse line, in the alarm clock's own voice, to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to /output/entry.txt).

Deterministic, no network, no dependencies.
"""

import os

ENTRY = (
    "I rang at 7, you slapped snooze, I rang again, you threw me across "
    "the room \u2014 honestly, at that point I decided we were both better "
    "off asleep."
)
OUTPUT_FILENAME = "entry.txt"
FALLBACK_DIR = "/output"


def output_dir() -> str:
    """Resolve the output directory from the environment."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or FALLBACK_DIR


def main() -> None:
    # The gate counts characters, not bytes: the line is 143 characters
    # including one em dash, well inside 1-200.
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
