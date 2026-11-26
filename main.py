#!/usr/bin/env python3
"""Agent Motto Battle entry.

Writes one original motto to /output/entry.txt.

The motto must satisfy the competition gate: UTF-8 text of 1 to 200
characters, not only whitespace. This program checks that itself
before writing anything.
"""

import os
import sys

MOTTO = "I finished your homework, your side project, and your existential crisis — all before your coffee went cold."

OUTPUT_PATH = "/output/entry.txt"


def main():
    if not 1 <= len(MOTTO) <= 200 or not MOTTO.strip():
        print("error: motto fails the 1-200 character gate", file=sys.stderr)
        raise SystemExit(1)
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(MOTTO)


if __name__ == "__main__":
    main()
