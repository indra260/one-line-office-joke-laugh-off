#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off — one-line joke about office life.

Writes the entry to /output/entry.txt.

The line: the company's "we're a family" corporate-speak, taken
literally. The twist is that if the company really is a family,
then the boss is Dad — and Dad owes an explanation for why the
allowance (the pay) hasn't kept up with inflation. It is fresh:
no printer, no Monday, no meeting-room punchline, just the most
overused piece of office jargon flipped into a pay joke everyone
in an open-plan office in 2026 will recognise instantly. Tight
at 95 characters, one line, punchline on the last word.

Pure Python 3 stdlib, fully deterministic: no network, no clock,
no randomness. The text is a fixed literal, so every run produces
byte-identical output.
"""

import os

# The entry: 95 characters, one line.
ENTRY = (
    "The company says we're a family, so I asked Dad why my "
    "allowance hasn't kept up with inflation."
)


def build_entry() -> str:
    """Return the single-line entry, enforcing the competition gate."""
    text = " ".join(ENTRY.split())
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters, got %d"
                         % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def main() -> None:
    text = build_entry()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Self-check: what was written must read back byte-identical.
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != text:
            raise RuntimeError("entry.txt round-trip mismatch")


if __name__ == "__main__":
    main()
