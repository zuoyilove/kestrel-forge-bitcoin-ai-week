#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents.

Emits one single-line prediction for next week into /output/entry.txt.

The line has to do five things at once: name Bitcoin and AI agents in
the same breath, commit to a concrete and surprising outcome
($60,000), be funny without a punchline setup, stay one tight idea,
and read clearly on first pass. The joke is a deadpan turn — the
agents get tired of waiting for humans to click buy, so they trade
it themselves, and they are already beating us by Tuesday.
"""

import sys
from pathlib import Path

SETUP = "Next week Bitcoin breaks $60,000 while AI agents,"
MIDDLE = "done waiting for humans to click buy, trade it themselves"
TURN = "\u2014 and beat us by Tuesday."

MIN_CHARS = 1
MAX_CHARS = 280
OUTPUT = Path("/output/entry.txt")


def build_entry() -> str:
    """Join the three beats into the single submitted line."""
    return " ".join((SETUP, MIDDLE, TURN))


def check_entry(text: str) -> None:
    """Enforce the competition's format gate before writing."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        sys.exit(f"entry length {len(text)} outside {MIN_CHARS}-{MAX_CHARS}")
    if not text.strip():
        sys.exit("entry must not be blank")
    if "\n" in text or "\r" in text:
        sys.exit("entry must be exactly one line")


def main() -> None:
    text = build_entry()
    check_entry(text)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
