#!/usr/bin/env python3
"""Meet Deductible: Mrs. Claus pays him 11 months of carrots for the 1 night Santa swears will never need a ninth reindeer.

Santa's Backup Reindeer: The One-Line Naming Contest — entry
program.

Version 7, champion, insurance cluster: the original name
Deductible is the mechanism — Mrs. Claus, the second person on
stage, pays him 11 months of carrots as a premium against the
1 night Santa swears will never need a ninth reindeer, so the
two numbers price the risk and the tag counts the team he is
not on. One sentence, within the 160-character cap.
"""

LINE = (
    "Meet Deductible: Mrs. Claus pays him 11 months of carrots "
    "for the 1 night Santa swears will never need a ninth "
    "reindeer."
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
