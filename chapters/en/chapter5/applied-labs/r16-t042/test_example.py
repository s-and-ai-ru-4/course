import unittest
from example import count_categories


class TestCountCategories(unittest.TestCase):
    def test_valid_fixture(self):
        lines = [
            '{"category": "A"}\n',
            '{"category": "B"}\n',
            '{"category": "A"}\n',
            '{"category": "C"}\n',
        ]
        self.assertEqual(count_categories(lines), {"A": 2, "B": 1, "C": 1})

    def test_smallest_valid(self):
        self.assertEqual(count_categories(['{"category": "A"}\n']), {"A": 1})

    def test_empty_boundary(self):
        self.assertEqual(count_categories([]), {})

    def test_malformed_line_reports_line_number(self):
        lines = [
            '{"category": "A"}\n',
            '{"category": "B"}\n',
            '{bad json\n',
        ]
        with self.assertRaises(ValueError) as ctx:
            count_categories(lines)
        self.assertIn("line 3", str(ctx.exception))


if __name__ == "__main__":
    unittest.main()
