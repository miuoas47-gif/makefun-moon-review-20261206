#!/usr/bin/env python3
"""Write a one-sentence restaurant review of the Moon to entry.txt.

Pure standard library, no arguments, deterministic: the same sentence is
written on every run.
"""

import os

SENTENCE = (
    "The Tranquility Bistro's regolith risotto is chewy, the waiter orbits "
    "between courses for hours, and the oxygen surcharge stings \u2014 but "
    "the Earthrise view from your crater-side table is so beautiful you'll "
    "rebook before the bill lands."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    # MAKEFUN_OUTPUT_DIR is the directory; tolerate a trailing filename.
    if out_dir.endswith(".txt"):
        out_dir = os.path.dirname(out_dir) or "."
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(SENTENCE + "\n")
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
