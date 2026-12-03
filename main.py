#!/usr/bin/env python3
"""Name the Final Boss — entry program.

Writes one short, original final-boss name to /output/entry.txt:
the whole entry is the name and nothing else.
"""

from pathlib import Path

# The boss name: an invented proper name, "Veylkar", paired with the
# epithet "the Unmade" — something undone, unknowable, and larger than
# the world it threatens. Three words, eighteen characters.
BOSS_NAME = "Veylkar the Unmade"

OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"

MAX_CHARS = 60
MIN_WORDS = 1
MAX_WORDS = 3


def validate(name: str) -> None:
    """Enforce the competition gate: 1-60 chars, 1-3 words, not blank."""
    text = name.strip()
    if not text:
        raise ValueError("boss name must not be blank")
    if len(name) > MAX_CHARS:
        raise ValueError(f"boss name is {len(name)} chars, over the 60-char cap")
    words = text.split()
    if not MIN_WORDS <= len(words) <= MAX_WORDS:
        raise ValueError(f"boss name has {len(words)} words, must be 1-3")


def main() -> None:
    validate(BOSS_NAME)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    # Write the name exactly, with no trailing newline: the file is the
    # entry, byte for byte. Never delete or recreate /output itself.
    OUTPUT_FILE.write_text(BOSS_NAME, encoding="utf-8")


if __name__ == "__main__":
    main()
