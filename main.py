#!/usr/bin/env python3
"""One-Line Memecoin Pitch — make.fun entry.

Writes one entry (at most 160 characters) to /output/entry.txt: an
invented memecoin name plus a single straight-faced pitch sentence.

Pure Python standard library only; no third-party packages, no network.
"""

import os
import sys

LINE = (
    "$NAPKIN: the only coin backed by a doodle on a bar napkin — every "
    "transfer is legally a sketch, yet the sketch keeps getting framed."
)

OUTPUT_PATH = "/output/entry.txt"


MAX_CHARS = 160


def validate(line: str) -> str | None:
    """Return an error message when the line breaks the gate, else None."""
    if not 1 <= len(line) <= MAX_CHARS:
        return f"line is {len(line)} characters, must be 1-{MAX_CHARS}"
    if line != line.strip() or not line.strip():
        return "line must not be only whitespace"
    if "\n" in line or "\r" in line:
        return "line must be a single line"
    if ":" not in line:
        return "pitch must name the coin, then pitch it after a colon"
    return None


def main() -> int:
    error = validate(LINE)
    if error is not None:
        print(error, file=sys.stderr)
        return 1

    directory = os.path.dirname(OUTPUT_PATH)
    os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE)

    print(f"Wrote {len(LINE)} characters to {OUTPUT_PATH}:")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
