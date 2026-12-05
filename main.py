#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line.

Writes one deterministic line to /output/entry.txt: a prediction/roast
about what AI does to one specific job (copy editor) by 2027.
No network, no randomness, no input read: the same bytes every run.
"""

import os

def assemble(*parts):
    """Join the named entry parts into the single entry line."""
    return "".join(parts)

OPENER = "Judge, by 2027 "
JOB = "the copy editor's job "
ACTION = "is deleting the em dash from every sentence "
CLOSER = "the AI swears a human wrote."

ENTRY = assemble(OPENER, JOB, ACTION, CLOSER)

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
