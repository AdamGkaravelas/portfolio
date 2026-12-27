"""Run three examples in memory."""

import sqlite3
from contextlib import closing
from io import StringIO

from bookings import review
from catalog import compare
from returns import prepare, record


def main() -> None:
    print("Catalog:", compare(["Poetry", "Art"], ["Art", "Music"], complete=False))
    with closing(sqlite3.connect(":memory:")) as db, db:
        prepare(db)
        for branch in ("North", "North", "West"):
            new = record(db, branch, 7, "The Blue Atlas")
            print(branch, "recorded" if new else "already recorded")
    for line, issue in review(StringIO("booking,day\nA,2024-02-29\nA,2025-02-29\n")):
        print(f"Line {line}: {issue}")


if __name__ == "__main__":
    main()
