#!/usr/bin/env python3
"""Santa's Backup Reindeer: The One-Line Naming Contest — entry
program.

Version 4, champion, planning-failure cluster: Deadline is who
Santa calls when eight reindeer, one glowing nose, and 364 days
of planning somehow are not enough — three load-bearing numbers
stack the escalation in one breath.
"""

LINE = (
    "Meet Deadline: the backup reindeer Santa calls only when "
    "eight reindeer, one glowing nose, and 364 days of planning "
    "somehow aren't enough."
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
