import unittest

from example import run_budget_trace, verify_trace_invariants


class TokenBudgetTraceTests(unittest.TestCase):
    def test_default_fixture_trace_and_invariants(self) -> None:
        result = run_budget_trace("one two three four", 3)
        verify_trace_invariants(result)
        self.assertEqual(
            [s.step for s in result.trace],
            ["input", "tokens", "budget", "retained", "removed", "final"],
        )
        self.assertEqual(result.final["retained_tokens"], ["one", "two", "three"])
        self.assertEqual(result.final["removed_count"], 1)
        self.assertTrue(result.final["truncated"])

    def test_empty_and_whitespace_inputs_retain_none(self) -> None:
        for empty_prompt in ("", "   \n\t "):
            result = run_budget_trace(empty_prompt, 3)
            verify_trace_invariants(result)
            self.assertEqual(result.final["retained_tokens"], [])
            self.assertEqual(result.final["removed_count"], 0)
            self.assertFalse(result.final["truncated"])

    def test_zero_budget_removes_all_tokens(self) -> None:
        result = run_budget_trace("one two", 0)
        verify_trace_invariants(result)
        self.assertEqual(result.final["retained_tokens"], [])
        self.assertEqual(result.final["removed_count"], 2)
        self.assertTrue(result.final["truncated"])

    def test_exact_fit_has_zero_removed(self) -> None:
        result = run_budget_trace("one two three", 3)
        verify_trace_invariants(result)
        self.assertEqual(result.final["retained_tokens"], ["one", "two", "three"])
        self.assertEqual(result.final["removed_count"], 0)
        self.assertFalse(result.final["truncated"])

    def test_negative_budget_rejected(self) -> None:
        with self.assertRaises(ValueError):
            run_budget_trace("one two", -1)

    def test_invalid_types_rejected(self) -> None:
        with self.assertRaises(TypeError):
            run_budget_trace(None, 3)  # type: ignore[arg-type]
        with self.assertRaises(TypeError):
            run_budget_trace("one two", False)  # type: ignore[arg-type]

    def test_invariant_checker_catches_corrupted_final_state(self) -> None:
        result = run_budget_trace("one two three four", 3)
        result.final["removed_count"] = 0
        with self.assertRaises(AssertionError):
            verify_trace_invariants(result)


if __name__ == "__main__":
    unittest.main()
