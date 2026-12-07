#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open — entry e1.

Writes a single forecast line (<=140 chars) to /output/entry.txt:
a concrete scene, a number, and a thing a person would say out loud
when the 2027 economic crisis hits.
"""

import os
import sys

LINE = (
    "March 2027: eggs hit $14 a dozen in Ohio, the checkout line curls "
    "past the milk, and a mother whispers, 'We're eating the receipt tonight.'"
)


def main() -> int:
    # Gate check, mirroring the sealed scorer: 1-140 chars, single line.
    if not 1 <= len(LINE) <= 140:
        raise SystemExit(f"line is {len(LINE)} chars, must be 1-140")
    if "\n" in LINE or not LINE.strip():
        raise SystemExit("line must be a single non-blank line")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
