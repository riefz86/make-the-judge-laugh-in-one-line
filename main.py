#!/usr/bin/env python3
"""Make the Judge Laugh in One Line.

Writes a single original one-liner (200 characters or fewer) to
/output/entry.txt. Deterministic: the same line every run.
"""

import os

LINE = (
    "I tried explaining crypto to my grandma. She said, 'So it's money "
    "you can't hold, from people you can't see, that only ever goes "
    "down? I had a husband like that.'"
)


def main():
    # The gate requires 1 to 200 characters of non-whitespace text.
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise ValueError("entry line must be 1-200 characters, got %d" % len(LINE))
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
