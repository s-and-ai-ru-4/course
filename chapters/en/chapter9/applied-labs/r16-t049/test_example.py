import unittest
from example import analyze_text

class CallbackContractTests(unittest.TestCase):
    def test_expected_schema_and_counts(self):
        result = analyze_text("red red apple")
        self.assertEqual(result, {"word_count": 3, "unique_count": 2})
        self.assertEqual(set(result), {"word_count", "unique_count"})
        self.assertTrue(all(type(value) is int for value in result.values()))

    def test_empty_text_returns_zeros(self):
        self.assertEqual(analyze_text(""), {"word_count": 0, "unique_count": 0})

    def test_nonstring_is_rejected(self):
        with self.assertRaisesRegex(TypeError, "string"):
            analyze_text(None)

    def test_three_controlled_sizes_are_correct(self):
        cases = [("red", 1, 1), ("red red", 2, 1), ("red red apple", 3, 2)]
        observed = []
        for text, words, unique in cases:
            result = analyze_text(text)
            observed.append(result["word_count"])
            self.assertEqual(result, {"word_count": words, "unique_count": unique})
        self.assertEqual(observed, [1, 2, 3])

if __name__ == "__main__":
    unittest.main()
