#!/usr/bin/env python3
"""What the Elevator Would Say — make.fun u-eager-stork-81-9647-what-the-elevator-would-say-90844958.

Writes a single elevator line (<= 120 characters, no trailing newline) to
/output/entry.txt, per the competition gate.
"""

import os

LINE = "Between floors 7 and 8, I have decided the man pressing every button like a piano walks the rest of the way."
# Checklist: 108 chars (90% of the 120 cap); first-person elevator voice;
# one scene (between floors 7 and 8), turn in the final clause ("walks the
# rest of the way"); specifics 7 / 8 / every button / piano; exactly one gag.


def main() -> None:
    # Self-check the gate before writing: 1-120 chars, single line, no
    # trailing newline. Fail loudly instead of ever emitting an invalid entry.
    if not (1 <= len(LINE) <= 120) or "\n" in LINE or not LINE.strip():
        raise SystemExit(f"entry violates gate: {len(LINE)} chars")
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
