#!/usr/bin/env python3
"""Write this entry's creature name and description to entry.txt.

Output goes to $MAKEFUN_OUTPUT_DIR (default /output) and is byte-identical
on every run: the text is a constant, nothing is sampled or timestamped.
"""

import os
import sys

# The artifact. entry.txt holds the same text as the readable source of truth;
# this constant is the fallback if the file is missing at run time.
TEXT = (
    "Pentimouse — the mouse a painter thought better of. On damp nights it "
    "rises through the varnish, runs its old route across the still life, "
    "and steals a pear that stopped existing in 1623."
)

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def artifact() -> str:
    """Return the entry text, preferring entry.txt next to this script."""
    try:
        with open(SOURCE, encoding="utf-8") as handle:
            text = handle.read().strip()
    except OSError:
        text = ""
    return text or TEXT


def main() -> int:
    text = artifact()
    if not 1 <= len(text) <= 280 or not text.strip():
        raise SystemExit("entry text fails the gate: %d characters" % len(text))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
