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


def main() -> int:
    if not 1 <= len(LINE) <= 160:
        print(f"line is {len(LINE)} characters, must be 1-160", file=sys.stderr)
        return 1
    if LINE != LINE.strip() or not LINE.strip():
        print("line must not be only whitespace", file=sys.stderr)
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
