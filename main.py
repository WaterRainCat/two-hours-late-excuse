#!/usr/bin/env python3
"""Two Hours Late, One Perfect Excuse — a make.fun $2 entry.

Writes the excuse text to /output/entry.txt (override with OUTPUT_PATH).
Gate: 1-180 characters, single line, 25 words max.
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry boss, my alarm rang inside a dream where I was already at work, "
    "so I stayed to finish that shift. Heading in now."
)


def validate(entry: str) -> None:
    """Enforce the bounty gate before anything is written."""
    assert "\n" not in entry, "entry must be a single line"
    assert 1 <= len(entry) <= 180, f"entry must be 1-180 chars, got {len(entry)}"
    assert len(entry.split()) <= 25, f"entry must be <=25 words, got {len(entry.split())}"


def main() -> None:
    validate(ENTRY)
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"words={len(ENTRY.split())} chars={len(ENTRY)} -> {output_path}")


if __name__ == "__main__":
    main()
