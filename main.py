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

    out = os.environ.get("ENTRY_OUTPUT")
    if not out:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
        out = os.path.join(out_dir, "entry.txt")
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    try:
        os.chmod(out, 0o644)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
