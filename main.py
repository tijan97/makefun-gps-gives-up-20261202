#!/usr/bin/env python3
"""Entry for make.fun bounty "Where the GPS Finally Gives Up".

Writes a single short line -- the thing a GPS actually says when it
finally stops trying to place you -- to /output/entry.txt.
"""
import os

ENTRY = "Recalculating... recalculating... You know what? I give up. You're on your own. Good luck."

assert len(ENTRY) <= 140, "entry exceeds the 140-char target"

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
