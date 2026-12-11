import json
import os
import subprocess
import sys
import unittest

from research_stats import mean


class MeanTests(unittest.TestCase):
    # --- ORIGINAL 6 TESTS (DO NOT MODIFY) ---
    def test_fraction(self):
        self.assertEqual(mean([1, 2]), 1.5)

    def test_negative(self):
        self.assertEqual(mean([-1, -2]), -1.5)

    def test_empty(self):
        with self.assertRaises(ValueError):
            mean([])

    def test_single(self):
        self.assertEqual(mean([3]), 3)

    def test_zero(self):
        self.assertEqual(mean([0, 0]), 0)

    def test_integer_mean(self):
        self.assertEqual(mean([2, 4, 6]), 4)


class CliTests(unittest.TestCase):
    # --- NEW TESTS ---
    @staticmethod
    def run_cli(*args):
        cli_path = os.path.join(os.path.dirname(__file__), "cli.py")
        return subprocess.run(
            [sys.executable, cli_path, *args],
            capture_output=True,
            text=True,
        )

    def test_cli_text_normal(self):
        result = self.run_cli("1", "2")
        self.assertEqual(result.returncode, 0)
        self.assertIn("count=2", result.stdout)
        self.assertIn("mean=1.5", result.stdout)
        self.assertIn("min=1", result.stdout)
        self.assertIn("max=2", result.stdout)

    def test_cli_json_negative_decimal(self):
        result = self.run_cli("-1", "2.5", "--json")
        self.assertEqual(result.returncode, 0)
        data = json.loads(result.stdout)
        self.assertEqual(
            data,
            {"count": 2, "mean": 0.75, "min": -1, "max": 2.5},
        )

    def test_cli_rejects_empty(self):
        result = self.run_cli()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Input error", result.stderr)

    def test_cli_rejects_non_numeric(self):
        result = self.run_cli("a")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("not a valid number", result.stderr)

    def test_cli_rejects_nan_and_inf(self):
        for raw in ("nan", "inf"):
            with self.subTest(raw=raw):
                result = self.run_cli(raw)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("not a finite number", result.stderr)


if __name__ == "__main__":
    unittest.main(verbosity=2)
