
import unittest
from example import apply_budget


class TestApplyBudget(unittest.TestCase):

    def test_normal_input(self):
        result = apply_budget("one two three four", 3)

        self.assertEqual(result["retained_tokens"], ["one", "two", "three"])
        self.assertEqual(result["removed_tokens"], 1)
        self.assertTrue(result["truncated"])

    def test_empty_input(self):
        result = apply_budget("", 3)

        self.assertEqual(result["retained_tokens"], [])
        self.assertEqual(result["removed_tokens"], 0)
        self.assertFalse(result["truncated"])

    def test_negative_budget(self):
        with self.assertRaises(ValueError):
            apply_budget("one two", -1)

    def test_float_budget(self):
        with self.assertRaises(TypeError):
            apply_budget("one two", 2.5)

    def test_string_budget(self):
        with self.assertRaises(TypeError):
            apply_budget("one two", "2")

    def test_expected_results_table(self):
        test_cases = [
            (
                "one two three four",
                3,
                {
                    "original_tokens": 4,
                    "budget": 3,
                    "retained_tokens": ["one", "two", "three"],
                    "removed_tokens": 1,
                    "truncated": True
                }
            ),
            (
                "",
                3,
                {
                    "original_tokens": 0,
                    "budget": 3,
                    "retained_tokens": [],
                    "removed_tokens": 0,
                    "truncated": False
                }
            ),
            (
                "alpha beta",
                0,
                {
                    "original_tokens": 2,
                    "budget": 0,
                    "retained_tokens": [],
                    "removed_tokens": 2,
                    "truncated": True
                }
            )
        ]

        for text, budget, expected in test_cases:
            with self.subTest(text=text, budget=budget):
                actual = apply_budget(text, budget)
                self.assertEqual(actual, expected)


if __name__ == "__main__":
    unittest.main()
