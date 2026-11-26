#!/usr/bin/env python3
"""Entrypoint: write the entry line to /output/entry.txt."""

import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    with open(os.path.join(HERE, "line.txt"), "r", encoding="utf-8") as fh:
        line = fh.read().strip()

    # Gate check: UTF-8 text of 1 to 200 characters, not only whitespace.
    if not line or len(line) > 200:
        raise SystemExit(f"line fails the gate: {len(line)} characters")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(line)

    # Round-trip verification: what landed must match the line byte for byte.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as fh:
        written = fh.read()
    if written != line:
        raise SystemExit("output does not match the entry line")

    print(line)


if __name__ == "__main__":
    main()
