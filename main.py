#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late — entry.

Writes exactly one line, 130 characters, to /output/entry.txt: the
funniest excuse for being late. Also prints the line.
"""
import os

LINE = (
    "Sorry I'm late — I got stuck behind a hearse, a wedding, and a "
    "man walking a tortoise, and I didn't want to rush anyone's big day."
)

assert "\n" not in LINE and len(LINE) <= 160  # one line, within the limit


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
