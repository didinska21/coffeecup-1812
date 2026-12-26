#!/usr/bin/env python3
"""Write the entry to /output/entry.txt."""

import os

ENTRY = "It's 3:00, I've been empty since 11, and by 3:10 I become a pen holder - the pens are already measuring me. Refill me or lose me to stationery."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
