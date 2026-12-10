#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Writes a single honest, checkable prediction about Bitcoin and AI agents
in 2027 to $MAKEFUN_OUTPUT_DIR/entry.txt (and to stdout).
"""
import os
import sys

LINE = (
    "By end-2027, at least one AI agent will hold its own Bitcoin wallet "
    "and pay for a real task without a human approving each step \u2014 "
    "probably under $100, probably messy, but no longer a demo."
)


def main() -> None:
    line = LINE.strip()
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters.
    # Write the line exactly, with no trailing newline, so the file holds
    # precisely the judged text.
    assert 1 <= len(line) <= 200, f"line is {len(line)} chars, must be 1-200"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/tmp/btc2027-run1")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    # No trailing newline on stdout either, so stdout is byte-identical
    # to entry.txt.
    sys.stdout.write(line)


if __name__ == "__main__":
    main()
