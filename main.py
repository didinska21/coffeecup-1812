#!/usr/bin/env python3
"""Write the entry to /output/entry.txt."""

import os

ENTRY = (
    "It's 3:00, dry since the 11:40 stand-up, and at 3:07 the pens move in — they're already measuring me for curtains. "
    "Refill me or lose me to stationery."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
