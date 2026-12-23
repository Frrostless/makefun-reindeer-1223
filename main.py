#!/usr/bin/env python3
"""Santa's Backup Reindeer: The One-Line Naming Contest — entry
program.

Version 2, labor cluster: Overtime negotiated before agreeing —
double carrots and two January days off are the load-bearing
terms Santa had to approve.
"""

LINE = (
    "Meet Overtime: the backup reindeer who agreed to cover "
    "Christmas Eve only after Santa approved double carrots and "
    "two days off in January."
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
