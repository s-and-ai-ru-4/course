import unittest
from example import BudgetResult, preflight

class BudgetScenarioTests(unittest.TestCase):
    def test_predict_output_question(self):
        # Q1: What remains at budget 3? The first three whitespace tokens.
        self.assertEqual(preflight("one two three four", 3), BudgetResult(["one", "two", "three"], 1, True))

    def test_diagnose_failure_question(self):
        # Q2: Why does budget -1 fail? Budgets cannot be negative.
        with self.assertRaisesRegex(ValueError, "non-negative"):
            preflight("one", -1)

    def test_choose_boundary_policy_question(self):
        # Q3: What should an empty prompt retain at budget 0? No tokens and no truncation.
        self.assertEqual(preflight("", 0), BudgetResult([], 0, False))

if __name__ == "__main__":
    unittest.main()
