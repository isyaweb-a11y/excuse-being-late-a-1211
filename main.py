#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late.

Writes one line to /output/entry.txt (1-120 chars, UTF-8): the funniest
excuse for being late. Stdlib only.

The excuse: the smart door lock recognised my face, asked if I was sure
about leaving, and honestly, neither of us was.
"""

import os

ENTRY = (
    "My smart lock recognised my face, asked if I was sure about leaving, "
    "and honestly, neither of us was."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 120, f"entry length {len(text)} out of gate"
    outdir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
