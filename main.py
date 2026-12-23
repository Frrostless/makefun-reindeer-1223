#!/usr/bin/env python3
"""Santa's Backup Reindeer: The One-Line Naming Contest — entry
program.

Version 3, theatre-understudy cluster: he has memorized all nine
parts including Rudolph's, and the spare red nose he brings is
the label beat.
"""

LINE = (
    "Meet Understudy: he has memorized all nine reindeer parts, "
    "including Rudolph's, and brings his own red nose just in "
    "case."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line length {len(LINE)} over cap"
    try:
        import os

        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as out:
        out.write(LINE + "\n")


if __name__ == "__main__":
    main()
