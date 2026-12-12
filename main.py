#!/usr/bin/env python3
"""Write the router's one-line excuse to /output/entry.txt."""

import os

LINE = (
    "I didn't drop you — I blinked red, heard the neighbour's microwave "
    "screaming on my channel, saw 47 devices fighting for one bar, "
    "and took my legally mandated union break."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
