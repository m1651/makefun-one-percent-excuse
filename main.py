#!/usr/bin/env python3
"""The One Percent Excuse: a laptop's dying line, written to /output/entry.txt."""

import os

LINE = "You ignored me at eighty, fifty, ten \u2014 so I'm dying on one percent to make you finally look at me."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
