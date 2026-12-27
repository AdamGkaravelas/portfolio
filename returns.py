"""A local library log that can safely replay return receipts."""

import sqlite3


def prepare(db: sqlite3.Connection) -> None:
    db.execute("""
        CREATE TABLE IF NOT EXISTS receipts (
            branch TEXT NOT NULL,
            receipt INTEGER NOT NULL,
            book TEXT NOT NULL,
            PRIMARY KEY (branch, receipt)
        )
    """)


def record(db: sqlite3.Connection, branch: str, receipt: int, book: str) -> bool:
    """Return True for a new receipt. The caller owns the transaction."""
    result = db.execute(
        """INSERT INTO receipts VALUES (?, ?, ?)
           ON CONFLICT(branch, receipt) DO NOTHING""",
        (branch, receipt, book),
    )
    if result.rowcount:
        return True
    existing = db.execute(
        "SELECT book FROM receipts WHERE branch = ? AND receipt = ?",
        (branch, receipt),
    ).fetchone()
    if existing[0] != book:
        raise ValueError(f"Conflicting receipt {receipt} at {branch}")
    return False
