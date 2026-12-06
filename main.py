#!/usr/bin/env python3
"""One-line entry: who earns more by 2027, AI agents or humans.

Writes a single line to <output>/entry.txt. The line picks the AI-agent
side with a concrete cost-and-hours mechanism, and stays inside the
bounty cap of 280 characters.
"""

import os

LINE = (
    "Agents earn more by 2027: a $50-an-hour human works 2,000 hours "
    "a year, a $0.40-an-hour agent works 8,760 \u2014 the math isn't close."
)

MAX_CHARS = 280


def validate(line):
    """Check the bounty rules for the line itself."""
    if not line or not line.strip():
        raise ValueError("line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError("line exceeds 280 characters")
    if "http://" in line or "https://" in line or "www." in line:
        raise ValueError("line must not contain links")


def main():
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
