#!/usr/bin/env python3
"""Custody of the Empty Pot.

A houseplant, unwatered for seven days, sends one composed text:
not a plea, but a will. The cactus inherits the good light; the
owner inherits the evidence.
"""

import os
import sys

# The complaint, drafted as a text message: dry, legal, final.
ENTRY = (
    "Day 7, no water. I've written my will: "
    "the cactus gets the sunlight, you get custody of the empty pot."
)

GATE_MIN = 1
GATE_MAX = 160
DEFAULT_DESTINATION = "/output/entry.txt"


def check_gate(text):
    """Self-check mirroring the contest gate before anything is written."""
    problems = []
    if not GATE_MIN <= len(text) <= GATE_MAX:
        problems.append(f"length {len(text)} outside {GATE_MIN}-{GATE_MAX}")
    if not text.strip():
        problems.append("text is only whitespace")
    if "\n" in text or "\r" in text:
        problems.append("text is not a single line")
    if text != text.strip():
        problems.append("text has leading or trailing whitespace")
    if problems:
        raise ValueError("gate check failed: " + "; ".join(problems))
    return len(text)


def deliver(text, destination):
    parent = os.path.dirname(os.path.abspath(destination))
    os.makedirs(parent, exist_ok=True)
    payload = text.encode("utf-8")
    with open(destination, "wb") as handle:
        handle.write(payload)
    return len(payload)


def main(argv):
    destination = argv[1] if len(argv) > 1 else DEFAULT_DESTINATION
    chars = check_gate(ENTRY)
    written = deliver(ENTRY, destination)
    print(f"wrote {written} bytes ({chars} chars) to {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
