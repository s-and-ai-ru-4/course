import unittest

from example import check_prompt_budget


class TestPromptBudget(unittest.TestCase):

    def test_normal_prompt(self):
        result = check_prompt_budget("one two three four", 3)
        self.assertEqual(result["retained_tokens"], ["one", "two", "three"])
        self.assertEqual(result["removed_tokens"], 1)
        self.assertTrue(result["truncated"])

    def test_empty_prompt(self):
        result = check_prompt_budget("", 3)
        self.assertEqual(result["retained_tokens"], [])
        self.assertEqual(result["removed_tokens"], 0)
        self.assertFalse(result["truncated"])

    def test_negative_budget(self):
        with self.assertRaises(ValueError):
            check_prompt_budget("one two", -1)

    def test_budget_larger_than_prompt(self):
        result = check_prompt_budget("one two", 5)
        self.assertEqual(result["retained_tokens"], ["one", "two"])
        self.assertEqual(result["removed_tokens"], 0)
        self.assertFalse(result["truncated"])

    def test_zero_budget(self):
        result = check_prompt_budget("one two", 0)
        self.assertEqual(result["retained_tokens"], [])
        self.assertEqual(result["removed_tokens"], 2)
        self.assertTrue(result["truncated"])


if __name__ == "__main__":
    unittest.main()
