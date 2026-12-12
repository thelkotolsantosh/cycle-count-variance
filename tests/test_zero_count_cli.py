"""Regression coverage for explicit zero stock and a surplus.

Run from the project root with
    python reconcile.py examples/book.csv examples/zero_count.csv
"""

import json
from pathlib import Path
import subprocess
import sys
import unittest


ROOT = Path(__file__).resolve().parents[1]
ARGS = [
    'reconcile.py',
    'examples/book.csv',
    'examples/zero_count.csv',
]


class CommandLineTest(unittest.TestCase):
    def run_cli(self, args):
        return subprocess.run(
            [sys.executable, "-X", "utf8", *args],
            cwd=ROOT, capture_output=True, encoding="utf-8", timeout=10,
        )

    def test_zero_count_report(self):
        result = self.run_cli(ARGS)
        self.assertEqual(result.returncode, 0, result.stderr)
        expected = (
            [{'bin': 'A',
              'sku': 'BRACKET',
              'book': 12,
              'count': 0,
              'delta': -12,
              'status': 'variance'},
             {'bin': 'B',
              'sku': 'SEAL',
              'book': 5,
              'count': 17,
              'delta': 12,
              'status': 'variance'},
             {'bin': 'C',
              'sku': 'BOLT',
              'book': 8,
              'count': 8,
              'delta': 0,
              'status': 'matched'}]
        )
        self.assertEqual(json.loads(result.stdout), expected)

    def test_missing_input_reports_error_without_partial_output(self):
        args = ARGS.copy()
        args[2] = "examples/missing-input.csv"
        result = self.run_cli(args)
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")
        self.assertTrue(result.stderr.strip())
        self.assertNotIn("Traceback", result.stderr)


if __name__ == "__main__":
    unittest.main()
