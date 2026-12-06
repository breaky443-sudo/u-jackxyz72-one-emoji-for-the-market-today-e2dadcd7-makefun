#!/usr/bin/env python3
"""One-line entry for the make.fun competition u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7.

Writes the exact entry text to /output/entry.txt (override with the
ENTRY_OUTPUT environment variable). Python 3 standard library only;
deterministic, no network, no randomness.
"""

import os
import unicodedata

ENTRY = '🫠'

MAX_CHARS = 280


def self_check():
    """Enforce the competition gate on ENTRY."""
    assert isinstance(ENTRY, str), "ENTRY must be a string"
    assert 1 <= len(ENTRY) <= MAX_CHARS, (
        f"ENTRY is {len(ENTRY)} chars, limit is {MAX_CHARS}"
    )
    # This competition allows exactly one emoji and nothing else.
    assert len(ENTRY) == 1, "ENTRY must be exactly one emoji"
    # No control characters may hide inside the entry.
    assert not any(ord(c) < 0x20 or ord(c) == 0x7F for c in ENTRY), (
        "ENTRY must not contain control characters"
    )
    # The single character must be a pictographic symbol (an emoji),
    # not a letter, digit or punctuation mark.
    assert unicodedata.category(ENTRY) == "So", (
        "ENTRY must be an emoji symbol, got category %s"
        % unicodedata.category(ENTRY)
    )
    assert ENTRY == ENTRY.strip(), "ENTRY must not have leading/trailing whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "ENTRY must be a single line"
    assert "  " not in ENTRY, "ENTRY must not contain consecutive spaces"
    ENTRY.encode("utf-8")  # must be valid UTF-8


def main():
    self_check()
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
