#!/usr/bin/env python3
"""Entry for the make.fun bounty "The Alarm Clock's Funniest Excuse".

Writes the alarm clock's one-line excuse to /output/entry.txt.
"""

import os

ENTRY = "I overslept too. Even I need an alarm for my alarm, and mine called in sick."


def main():
    # The gate requires 1-100 characters on a single line.
    assert 1 <= len(ENTRY) <= 100, "entry must be 1-100 characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
