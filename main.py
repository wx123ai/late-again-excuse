#!/usr/bin/env python3
"""Write this bounty entry to $MAKEFUN_OUTPUT_DIR/entry.txt.

The entry is a single fixed sentence. The program uses only the
standard library, touches no network or clock, and takes no random
input, so every run writes the same bytes.
"""

import os
from pathlib import Path

ENTRY = "Sorry I'm late \u2014 my alarm went off, I snoozed it in my sleep, and woke up an hour later completely convinced it was Saturday."


def entry_is_valid(text):
    """One line, one sentence, inside the gate's character limit."""
    return (
        1 <= len(text) <= 140
        and "\n" not in text
        and text.count(".") == 1
        and text.endswith(".")
        and text == text.strip()
    )


def main():
    if not entry_is_valid(ENTRY):
        raise SystemExit("entry fails the one-line gate")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    if target.read_bytes() != ENTRY.encode("utf-8"):
        raise SystemExit("entry.txt on disk does not match the entry")
    print(ENTRY)


if __name__ == "__main__":
    main()
