#!/usr/bin/env python3
"""Meet Spare: the backup reindeer who has rehearsed the full route 364 nights for the one Christmas Eve Santa insists will go perfectly.

Santa's Backup Reindeer: The One-Line Naming Contest — entry
program.

Version 6, champion, rehearsal cluster: the name Spare is the
mechanism — a whole career spent rehearsing the full route for
364 nights against the single Christmas Eve his boss insists
will go perfectly, so his entire job is preparation for an
event Santa denies can happen. The two numbers carry the joke.
One sentence, within the 160-character cap.
"""

LINE = (
    "Meet Spare: the backup reindeer who has rehearsed the full "
    "route 364 nights for the one Christmas Eve Santa insists "
    "will go perfectly."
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
