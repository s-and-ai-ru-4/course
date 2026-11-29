import unittest
from example import char_to_token_direct, char_to_token_table, validate_spans


class TestTokenCharAlignment(unittest.TestCase):
    def setUp(self):
        self.text = "red apple"
        self.spans = [(0, 3), (4, 9)]

    def test_red_apple_character_and_space_mapping(self):
        # Character 5 ('p' in "apple") maps to token 1
        self.assertEqual(char_to_token_direct(self.text, self.spans, 5), 1)
        # Index 3 (' ') separates tokens and maps to None
        self.assertIsNone(char_to_token_direct(self.text, self.spans, 3))

    def test_compare_direct_vs_independent_table(self):
        table = char_to_token_table(self.text, self.spans)
        expected_table = [0, 0, 0, None, 1, 1, 1, 1, 1]
        self.assertEqual(table, expected_table)
        for idx in range(len(self.text)):
            self.assertEqual(char_to_token_direct(self.text, self.spans, idx), table[idx])

    def test_boundary_edges(self):
        self.assertEqual(char_to_token_direct(self.text, self.spans, 0), 0)
        self.assertIsNone(char_to_token_direct(self.text, self.spans, 3))
        self.assertEqual(char_to_token_direct(self.text, self.spans, 4), 1)
        self.assertEqual(char_to_token_direct(self.text, self.spans, 8), 1)

    def test_invalid_overlapping_or_out_of_bounds(self):
        with self.assertRaises(ValueError):
            validate_spans(self.text, [(0, 5), (4, 9)])
        with self.assertRaises(IndexError):
            char_to_token_direct(self.text, self.spans, 9)


if __name__ == "__main__":
    unittest.main()
