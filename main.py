#!/usr/bin/env python3
"""Entry for make.fun's 'The Comment Above the Code' bounty.

Writes one line -- the comment a developer left above fragile production
code, funny because it is true -- to /output/entry.txt.
"""

import os

LINE = (
    "// Deleting this function deletes four customers. "
    "We know which four. We send them a card every Christmas."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
