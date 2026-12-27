import sqlite3
import unittest
from io import StringIO

from bookings import review
from catalog import Changes, compare
from returns import prepare, record


class CatalogTests(unittest.TestCase):
    def test_partial(self):
        self.assertEqual(compare(["a"], [], complete=False).removed, None)

    def test_complete(self):
        self.assertEqual(compare(["a"], [], complete=True).removed, ("a",))

    def test_stable_and_unique(self):
        current = iter(["c", "a", "b", "c"])
        self.assertEqual(compare(["b"], current, complete=True), Changes(("a", "c"), ()))


class ReceiptTests(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)
        prepare(self.db)
        record(self.db, "North", 3, "Atlas")

    def test_replay(self):
        self.assertFalse(record(self.db, "North", 3, "Atlas"))
        self.assertEqual(self.db.execute("SELECT COUNT(*) FROM receipts").fetchone()[0], 1)

    def test_branch_scope(self):
        self.assertTrue(record(self.db, "West", 3, "Maps"))

    def test_conflict_preserves_first_record(self):
        with self.assertRaises(ValueError):
            record(self.db, "North", 3, "Maps")
        self.assertFalse(record(self.db, "North", 3, "Atlas"))

    def test_quoted_title(self):
        self.assertTrue(record(self.db, "West", 5, "A Reader's Guide"))


class BookingTests(unittest.TestCase):
    def test_leap_day_and_leading_zero(self):
        self.assertEqual(review(StringIO("booking,day\n03,2024-02-29\n3,2024-02-29")), [])

    def test_multiple_issues(self):
        issues = review(StringIO("booking,day\nA,2025-01-01\n A ,2025-02-29"))
        self.assertEqual(issues, [(3, "duplicate of line 2"), (3, "expected a valid YYYY-MM-DD date")])

    def test_missing_id(self):
        self.assertEqual(review(StringIO("booking,day\n ,2025-04-04")), [(2, "missing booking ID")])

    def test_wrong_width(self):
        self.assertEqual(review(StringIO("booking,day\nA")), [(2, "expected two fields")])

    def test_wrong_header(self):
        with self.assertRaises(ValueError):
            review(StringIO("day,booking"))
