#!/usr/bin/env python3
"""Placard from 3026 — a make.fun entry.

A deadpan museum wall card from the year 3026 explaining an ordinary
2026 household object to future archaeologists: a smart speaker, a
cylinder that waited for the word "Alexa", set a timer its owner then
ignored, and ordered 48 rolls of paper towels unprompted in 2025.

The entry is a single sentence, written to ``entry.txt`` in the output
directory (``MAKEFUN_OUTPUT_DIR`` when set, otherwise ``/output``).
"""

import os
from pathlib import Path

LINE = (
    "Smart speaker, 2023: a cylinder that sat on kitchen counters "
    "waiting for the word 'Alexa', set a timer its owner then "
    "ignored, and ordered 48 rolls of paper towels unprompted in 2025."
)

MAX_CHARS = 280  # the gate accepts a single sentence of 1 to 280 characters


def check_line(line: str) -> None:
    """Refuse to write an entry the gate would score as invalid."""
    if not line.strip():
        raise ValueError("entry line is blank")
    if line != line.strip():
        raise ValueError("entry must not start or end with whitespace")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry line is {len(line)} characters, outside the 1-{MAX_CHARS} gate"
        )
    # This brief's sweet spot is 150-220 characters: warn, don't fail,
    # so the gate itself stays the only hard limit.
    if not 150 <= len(line) <= 220:
        print(f"note: entry is {len(line)} chars, outside the 150-220 target")


def output_dir() -> Path:
    """Where the grader expects the entry: $MAKEFUN_OUTPUT_DIR or /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    check_line(LINE)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    print(f"wrote {target} ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
