#!/usr/bin/env python3
"""Fortune in One Breath — make.fun entry.

Writes one original single-sentence fortune for a human living in 2026
to /output/entry.txt: short enough to fit a paper slip, wise enough to
keep in a wallet.

Deterministic: every run writes the same bytes. Standard library only.
The output path is absolute, so the program never depends on the
current working directory.
"""

import sys

FORTUNE = "Your phone will still be there tomorrow; the moment in front of you won't."
OUT = "/output/entry.txt"
LIMIT = 80


def main() -> int:
    line = FORTUNE.strip()
    if not 1 <= len(line) <= LIMIT or "\n" in line:
        print(f"entry fails the gate: {len(line)} chars", file=sys.stderr)
        return 1
    with open(OUT, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    # Read back and confirm the file holds exactly the line we meant.
    written = open(OUT, encoding="utf-8").read()
    if written != line + "\n":
        print("entry round-trip mismatch", file=sys.stderr)
        return 1
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
