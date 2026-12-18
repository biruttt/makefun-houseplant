#!/usr/bin/env python3
"""Houseplant's One-Line Complaint: Comedy Sprint entry."""

import os

ENTRY = "Day 7 without water: I've started telling the cactus your secrets, and he judges you too."


def main():
    print(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        entry_path = os.path.join(output_dir, "entry.txt")
        with open(entry_path, "w", encoding="utf-8", newline="") as handle:
            handle.write(ENTRY)


if __name__ == "__main__":
    main()
