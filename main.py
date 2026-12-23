#!/usr/bin/env python3
"""Meet Airbag: the backup reindeer who trains 364 nights a year for the one crash Santa swears will never happen.

Santa's Backup Reindeer: The One-Line Naming Contest — entry program.

Version 5, champion, emergency-only cluster: Airbag is a name
that is its own mechanism — it only matters in the instant
everything goes wrong, and is dead weight until then. The two
numbers carry the joke: 364 nights of training against a
single crash Santa insists will never happen, so the backup's
whole career is preparation for an event his boss denies.
"""

LINE = (
    "Meet Airbag: the backup reindeer who trains 364 nights a "
    "year for the one crash Santa swears will never happen."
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
