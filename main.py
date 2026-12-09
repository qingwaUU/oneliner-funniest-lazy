#!/usr/bin/env python3
"""The Funniest Lazy One-Liner - make.fun entry.

Writes one lazy one-liner to /output/entry.txt.
Stdlib only, deterministic, no network.
"""

import os

ENTRY = "I was going to write a joke about laziness, but I couldn't be bothered \u2014 so this is it."

def main():
    os.makedirs("/output", exist_ok=True)
    # Write exactly the entry line, no trailing newline: the gate
    # counts the file's characters, so the file must be the line itself.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
