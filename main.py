#!/usr/bin/env python3
"""Museum of the Year 3000 - make.fun entry.

ENTRY_LINE is the museum label a museum in the year 3000 puts beside an
ordinary object from today - a password sticky note, read by future
curators as a sacred tablet - to /output/entry.txt: a single line of
1-200 characters, in English. Pure standard library, deterministic,
and byte-identical on repeated runs.
"""

import os

ENTRY_LINE = (
    "Exhibit 12: \"Password Sticky Note.\" Sacred tablet. Believers "
    "pinned their secret words to the shrine wall in plain sight, "
    "so the gods \u2014 and everyone \u2014 could read them."
)


def validate_line(line: str) -> str:
    """Validate the entry line: a single line of 1-200 characters."""
    cleaned = line.strip()
    if not 1 <= len(cleaned) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(cleaned)}")
    if cleaned != line:
        raise ValueError("entry must be a single line with no surrounding whitespace")
    return cleaned


def main() -> None:
    entry = validate_line(ENTRY_LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(entry + "\n")


if __name__ == "__main__":
    main()
