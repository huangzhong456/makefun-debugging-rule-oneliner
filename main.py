#!/usr/bin/env python3
"""Entry for make.fun "The One-Sentence Debugging Rule".

Writes one debugging rule, at most 200 characters, that helps
developers and AI coding agents find and fix bugs faster,
to /output/entry.txt.
"""

import os

RULE = (
    "Bug won't reproduce? Before touching code, make it fail on "
    "demand: write the smallest failing test first, then fix only "
    "what that test proves is broken."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RULE)


if __name__ == "__main__":
    main()
