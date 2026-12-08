#!/usr/bin/env python3
"""The funniest thing your phone would say if it could talk.

Writes exactly one line of text to /output/entry.txt.
Stdlib only. No network, no Pillow.
"""
import os

LINE = "You say 'just five more minutes' to me every night. I've been counting. It's been four years."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
