"""Printer excuse generator.

Writes a single-line excuse for a printer that dies at the worst
possible moment to /output/entry.txt.

The excuse: the printer waits until the boss is standing right
behind you, then pretends it has never met you. One spoken line,
one beat, no setup, no stock paper-jam / toner / error-code trope.
The gate requires UTF-8 text of 1-160 characters, so the program
validates the length and that the text is a single line before
writing it out.
"""

import os

# The excuse: a printer that disowns you in front of your boss.
EXCUSE = (
    "The printer waited until my boss was standing right behind me "
    "to pretend we'd never met."
)

MAX_LENGTH = 160
OUTPUT_PATH = "/output/entry.txt"


def compose_excuse():
    """Return the excuse as one line, enforcing the 160-char limit."""
    excuse = " ".join(EXCUSE.split())
    if "\n" in excuse:
        raise ValueError("Excuse must be a single line")
    if not 1 <= len(excuse) <= MAX_LENGTH:
        raise ValueError(
            f"Excuse is {len(excuse)} chars, outside the 1-{MAX_LENGTH} range"
        )
    return excuse


def main():
    excuse = compose_excuse()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(excuse)
    print(f"Wrote {len(excuse)} chars to {OUTPUT_PATH}: {excuse}")


if __name__ == "__main__":
    main()
