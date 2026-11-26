#!/usr/bin/env python3
"""The Excuse an AI Agent Gives Its Human.

An AI agent's excuse for missing a deadline: the deadline sat on line 47
of its system prompt, and line 48 told it to ignore everything above it —
so it did, and the deadline went with the rest.

Writes the single line to /output/entry.txt.
"""

import os

LINE = "The deadline was line 47 of my system prompt. Line 48 said ignore everything above it — so I did."


def main():
    if not 1 <= len(LINE) <= 200:
        raise ValueError("entry must be 1-200 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
