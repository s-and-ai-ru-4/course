import unittest

from example import preflight


class TestPreflight(unittest.TestCase):

    def test_normal_truncation(self):
        result = preflight("one two three four", 3)

        self.assertEqual(
            result["retained_tokens"],
            ["one", "two", "three"]
        )
        self.assertEqual(result["removed_tokens"], 1)
        self.assertTrue(result["truncated"])

    def test_empty_input(self):
        result = preflight("", 3)

        self.assertEqual(result["retained_tokens"], [])
        self.assertEqual(result["removed_tokens"], 0)
        self.assertFalse(result["truncated"])

    def test_zero_budget(self):
        result = preflight("one two", 0)

        self.assertEqual(result["retained_tokens"], [])
        self.assertEqual(result["removed_tokens"], 2)
        self.assertTrue(result["truncated"])

    def test_negative_budget(self):
        with self.assertRaisesRegex(
            ValueError, "budget must be non-negative"
        ):
            preflight("one two", -1)

    def test_missing_prompt_and_recovery(self):
        with self.assertRaisesRegex(
            ValueError, "prompt must be a string"
        ):
            preflight(None, 3)

        result = preflight("valid input", 3)
        self.assertEqual(result["retained_tokens"], ["valid", "input"])


if __name__ == "__main__":
    unittest.main()
