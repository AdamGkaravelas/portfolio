"""Check workshop booking IDs and calendar dates without changing the file."""

import csv
from datetime import date
from typing import TextIO


def review(source: TextIO) -> list[tuple[int, str]]:
    """Return one issue per failed check, with the input line number."""
    rows = csv.reader(source, strict=True)
    if next(rows, None) != ["booking", "day"]:
        raise ValueError("Expected header booking,day")
    issues = []
    first_seen = {}
    for row in rows:
        line = rows.line_num
        if len(row) != 2:
            issues.append((line, "expected two fields"))
            continue
        booking, day = (field.strip() for field in row)
        if not booking:
            issues.append((line, "missing booking ID"))
        elif booking in first_seen:
            issues.append((line, f"duplicate of line {first_seen[booking]}"))
        else:
            first_seen[booking] = line
        try:
            if date.fromisoformat(day).isoformat() != day:
                raise ValueError
        except ValueError:
            issues.append((line, "expected a valid YYYY-MM-DD date"))
    return issues
