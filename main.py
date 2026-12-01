#!/usr/bin/env python3
"""Standup Alibi Sprint entry.

Writes one line: the funniest excuse for missing the morning standup.
Deterministic: the same line, byte for byte, on every run. Stdlib only.
"""

import os
import sys

ENTRY = (
    # One breath, one twist: the cat doesn't just cause the absence, she
    # escalates it into a meeting of her own. Concrete detail: 47 tabs, a 1:1.
    "Sorry I missed standup \u2014 my cat sat on the keyboard, opened 47 tabs, "
    "and booked herself a 1:1 with my manager, so technically I'm still in a meeting."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    line = ENTRY
    if not (1 <= len(line) <= 180):
        print(f"entry is {len(line)} chars, must be 1-180", file=sys.stderr)
        return 1
    if "\n" in line or not line.strip():
        print("entry must be a single non-blank line", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {len(line)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
