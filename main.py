#!/usr/bin/env python3
"""Emit one honest wallet line for the day after payday."""

from pathlib import Path

LINE = (
    "Yesterday I held $1,840; Delgado Auto took $1,612 for Marta's brakes, "
    "then my last $19 bought gas-station roses. She drove. I walked."
)


def check_line(text):
    # A payday confession must fit on one breath and still say something.
    if not 1 <= len(text) <= 200 or not text.strip() or "\n" in text:
        raise ValueError("wallet confession fell outside its one-line leash")
    text.encode("utf-8")
    return text


def main():
    line = check_line(LINE)
    try:
        target = Path("/output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(line, encoding="utf-8")
    except OSError:
        target = Path("./output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
