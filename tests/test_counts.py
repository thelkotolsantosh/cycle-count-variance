from io import StringIO
import unittest

from reconcile import reconcile


def run(book, count):
    header = "bin,sku,units\n"
    return reconcile(StringIO(header + book), StringIO(header + count))


class Counts(unittest.TestCase):
    def test_missing_vs_zero(self):
        rows = run("A,X,3\nB,X,3", "A,X,0\nC,X,4")
        self.assertEqual([(r["status"], r["delta"]) for r in rows],
                         [("variance", -3), ("uncounted", None), ("unlisted", None)])

    def test_surplus_and_match(self):
        self.assertEqual([r["delta"] for r in run("B,Y,1\nA,X,0", "A,X,2\nB,Y,1")], [2, 0])

    def test_empty(self):
        self.assertEqual(run("", ""), [])

    def test_invalid_sheets(self):
        for rows in ["A,X,4\nA,X,2", ",X,3", "A,Y,-1", "A,Y,1.2", "A,Y"]:
            with self.subTest(rows=rows), self.assertRaises(ValueError):
                run("", rows)
