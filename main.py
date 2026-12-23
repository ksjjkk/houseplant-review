#!/usr/bin/env python3
"""Your Houseplant Writes Your Performance Review.

Writes one line to /output/entry.txt, in plain English, within
make.fun's 200-character cap. The grader reads /output/entry.txt,
so the file holds exactly the line, with no trailing newline.
"""

import os

LINE = "Performance review: waters me like a rumor, moves me for sunlight once a quarter, then leaves for two weeks. Verdict: meets no expectations, still alive out of spite."


def main() -> None:
    # The grader runs this as: python3 -P -s /bot/main.py (Python 3.13),
    # so this file imports only the standard library.
    assert len(LINE) <= 200, f"line is {len(LINE)} chars, over the 200 cap"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
