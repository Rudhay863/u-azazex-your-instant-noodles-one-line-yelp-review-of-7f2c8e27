#!/usr/bin/env python3
"""One-line Yelp review, spoken by a pack of instant noodles."""

import os

LINE = (
    "★★☆☆☆ Third visit this week: 2:07 a.m., eaten standing over the sink "
    "while he apologised to the kettle and promised \"tomorrow I'll be "
    "better\" — sir, I expire in March; you still have time."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    assert "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        out = "/output/entry.txt"
        with open(out, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        out = "entry.txt"
        with open(out, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} chars -> {out})")


if __name__ == "__main__":
    main()
