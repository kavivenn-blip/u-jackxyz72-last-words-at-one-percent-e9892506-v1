#!/usr/bin/env python3
"""Last Words at One Percent — make.fun bounty u-jackxyz72-last-words-at-one-percent-e9892506.

Writes exactly one line — the last words of a phone battery at 1% — to
/output/entry.txt. Standard library only, deterministic, no network.
"""
import os

ENTRY = "Your unsent text says 'on my way'. I've been 1% for eleven minutes. You're still on the couch. Send it yourself. The red bar is done waiting."

def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
