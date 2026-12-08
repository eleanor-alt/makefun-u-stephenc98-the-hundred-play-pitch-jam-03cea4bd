"""The Hundred-Play Pitch Jam — entry writer.

Writes a four-line original game pitch (Name, Hook, Core loop, Why replay)
to /output/entry.txt, after validating it against the competition gate:
UTF-8 text of 1-800 characters, within 120 words, exactly four non-empty
lines, one per required part, with no leading or trailing whitespace.

Honours MAKEFUN_OUTPUT_DIR when set, otherwise writes to /output.
Standard library only.
"""

import os
import sys

ENTRY = """Name: The Tide Librarian
Hook: You shelve books that rewrite themselves overnight, and every dawn the library rebuilds its rooms around whichever stories yesterday's readers loved most.
Core loop: In the first thirty seconds you snatch a runaway book, follow its glowing trail through the shifting shelves, and shelve it before its story leaks into the wrong aisle.
Why replay: Every night the library reshuffles from the books you shelved and the ones you lost, so no two mornings share a floor plan, a shelf, or a runaway book."""

LABELS = ("Name:", "Hook:", "Core loop:", "Why replay:")

MAX_CHARS = 800
MAX_WORDS = 120


def validate(entry: str) -> None:
    """Raise ValueError if the entry breaks any part of the gate."""
    if not entry or entry != entry.strip():
        raise ValueError("entry must not be empty or have leading/trailing whitespace")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} characters, over the {MAX_CHARS} limit")
    if len(entry.split()) > MAX_WORDS:
        raise ValueError(f"entry is {len(entry.split())} words, over the {MAX_WORDS} limit")
    lines = entry.split("\n")
    if len(lines) != len(LABELS):
        raise ValueError(f"entry must have exactly {len(LABELS)} lines, got {len(lines)}")
    for label, line in zip(LABELS, lines):
        if not line.startswith(label):
            raise ValueError(f"line {label!r} is missing or out of order: {line!r}")
        if not line[len(label):].strip():
            raise ValueError(f"line {label!r} has no content after the label")
        if line != line.strip():
            raise ValueError(f"line {label!r} has leading/trailing whitespace")


def main() -> int:
    try:
        validate(ENTRY)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)

    # Round-trip check: the file on disk must be byte-identical to the
    # validated entry, so a write failure can never pass silently.
    with open(out_path, encoding="utf-8") as fh:
        written = fh.read()
    if written != ENTRY:
        print("error: written entry.txt does not match the validated entry",
              file=sys.stderr)
        return 1
    validate(written)

    print(f"Wrote {out_path}: {len(ENTRY)} characters, {len(ENTRY.split())} words, "
          f"{len(ENTRY.splitlines())} lines")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
