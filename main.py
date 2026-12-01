#!/usr/bin/env python3
"""Placard from 3026: Explain a 2026 Household Object to Future Archaeologists.

Reads placard.txt (shipped in this repository) and writes it, byte for byte,
to the entry output: $ENTRY_OUTPUT if set, otherwise
$MAKEFUN_OUTPUT_DIR/entry.txt, otherwise /output/entry.txt.
No arguments, no network, no randomness: fully deterministic.
"""
import os
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "placard.txt"), "r", encoding="utf-8") as f:
        text = f.read()
    if not text.endswith("\n"):
        text += "\n"
    if not text.strip():
        raise SystemExit("placard.txt is empty; refusing to write an empty entry")

    out = os.environ.get("ENTRY_OUTPUT")
    if not out:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
        out = os.path.join(out_dir, "entry.txt")
    out_dir = os.path.dirname(os.path.abspath(out))
    os.makedirs(out_dir, exist_ok=True)
    # Write atomically: a temp file in the same directory, then rename, so a
    # failed run never leaves a half-written entry.txt behind.
    tmp = os.path.join(out_dir, ".entry.txt.tmp")
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(tmp, 0o644)
    os.replace(tmp, out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
