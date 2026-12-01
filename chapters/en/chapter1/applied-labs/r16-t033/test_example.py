import unittest

from example import (
    EXPECTED_CASES,
    compare_approaches,
    independent_budget_calculation,
    preflight_token_budget,
)


class TokenBudgetPreflightTests(unittest.TestCase):
    def test_truncates_four_tokens_at_budget_three(self) -> None:
        result = preflight_token_budget("one two three four", 3)
        self.assertEqual(result.total_tokens, 4)
        self.assertEqual(result.retained_tokens, ["one", "two", "three"])
        self.assertEqual(result.removed_count, 1)
        self.assertTrue(result.truncated)

    def test_exact_fit_retains_all_without_truncation(self) -> None:
        result = preflight_token_budget("one two three", 3)
        self.assertEqual(result.retained_tokens, ["one", "two", "three"])
        self.assertEqual(result.removed_count, 0)
        self.assertFalse(result.truncated)

    def test_empty_and_whitespace_inputs_retain_none(self) -> None:
        for empty_prompt in ("", "   \t\n  "):
            result = preflight_token_budget(empty_prompt, 3)
            self.assertEqual(result.total_tokens, 0)
            self.assertEqual(result.retained_tokens, [])
            self.assertEqual(result.removed_count, 0)
            self.assertFalse(result.truncated)

    def test_zero_budget_removes_all_tokens(self) -> None:
        result = preflight_token_budget("one two", 0)
        self.assertEqual(result.retained_tokens, [])
        self.assertEqual(result.removed_count, 2)
        self.assertTrue(result.truncated)

    def test_negative_budget_raises_value_error(self) -> None:
        with self.assertRaises(ValueError):
            preflight_token_budget("one two", -1)
        with self.assertRaises(ValueError):
            independent_budget_calculation("one two", -5)

    def test_invalid_types_raise_type_error(self) -> None:
        with self.assertRaises(TypeError):
            preflight_token_budget(123, 3)  # type: ignore[arg-type]
        with self.assertRaises(TypeError):
            preflight_token_budget("one two", True)  # type: ignore[arg-type]
        with self.assertRaises(TypeError):
            preflight_token_budget("one two", 1.5)  # type: ignore[arg-type]

    def test_direct_and_independent_match_expected_table(self) -> None:
        comparisons = compare_approaches()
        self.assertEqual(len(comparisons), len(EXPECTED_CASES))
        for prompt, budget, direct, independent, matches in comparisons:
            with self.subTest(prompt=prompt, budget=budget):
                self.assertEqual(direct, independent)
                self.assertTrue(matches)


if __name__ == "__main__":
    unittest.main()
