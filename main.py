#!/usr/bin/env python3
"""Release Notes From Real Life — make.fun bounty entry.

Writes a single brutally honest changelog line (at most 160 characters)
for an everyday habit to /output/entry.txt (or the path in ENTRY_OUTPUT).
Standard library only, deterministic.

The entry: "v2.3 [BUG-1042]: Fixed bug where I checked my phone for one
minute. It is now 1:47 a.m. and I can name a stranger's dog."

Why this line: it reads as a real release note (version number + invented
bug ID + "Fixed bug"), names a concrete moment and number (1:47 a.m.) and a
concrete object (a stranger's dog), puts its funniest phrase last, and stays
flat and factual with no motivational uplift. The joke fits doomscrolling
and no other habit.
"""

import os
import sys

ENTRY = (
    "v2.3 [BUG-1042]: Fixed bug where I opened my phone 'for just a minute'. "
    "It is now 1:47 a.m. and I can name a stranger's dog."
)

# Gate from the kit's RULES.txt: /output/entry.txt must be UTF-8 text of
# 1 to 160 characters, not only white space; plain ASCII, no em dash.
MAX_ENTRY_CHARS = 160


def validate_entry(entry: str) -> None:
    """Fail loudly instead of writing an entry the gate would refuse."""
    if not entry or not entry.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(entry) > MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry is {len(entry)} characters, gate allows at most "
            f"{MAX_ENTRY_CHARS}"
        )
    try:
        entry.encode("ascii")
    except UnicodeEncodeError:
        raise ValueError("entry must be plain ASCII")
    if "\u2014" in entry or "\u2013" in entry:
        raise ValueError("entry must not contain em/en dashes")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")


def main() -> int:
    try:
        validate_entry(ENTRY)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
