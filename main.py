#!/usr/bin/env python3
"""Santa's Backup Reindeer: The One-Line Naming Contest — entry
program.

Version 1, GPS cluster: the name is the mechanism — a reindeer
who navigates only by GPS and broadcasts every wrong turn to the
whole sleigh, putting Santa's crew on stage as the audience.
"""

LINE = (
    "Meet Recalculating: the backup reindeer who only flies by "
    "GPS and announces every wrong turn to the entire sleigh."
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
