import unittest
from example import BudgetResult, preflight

class BudgetTests(unittest.TestCase):
    def test_budget_three_reports_retained_and_removed(self):
        self.assertEqual(preflight("one two three four", 3), BudgetResult(["one", "two", "three"], 1, True))

    def test_empty_text_retains_none(self):
        self.assertEqual(preflight("", 3), BudgetResult([], 0, False))

    def test_negative_budget_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "non-negative"):
            preflight("one", -1)

if __name__ == "__main__":
    unittest.main()
