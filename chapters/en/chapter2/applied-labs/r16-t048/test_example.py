import unittest
from example import Split, chronological_split

class ChronologicalSplitTests(unittest.TestCase):
    def test_ten_ordered_observations_split_six_two_two(self):
        result = chronological_split([(i, str(i)) for i in range(10)])
        self.assertEqual([len(result.train), len(result.validation), len(result.test)], [6, 2, 2])
        self.assertLess(max(t for t, _ in result.train), min(t for t, _ in result.validation))
        self.assertLess(max(t for t, _ in result.validation), min(t for t, _ in result.test))

    def test_shuffled_input_is_sorted(self):
        result = chronological_split([(2, "c"), (0, "a"), (1, "b"), (3, "d"), (4, "e")])
        self.assertEqual([t for t, _ in result.train + result.validation + result.test], [0, 1, 2, 3, 4])

    def test_duplicate_timestamp_fails_then_valid_input_recovers(self):
        with self.assertRaisesRegex(ValueError, "unique"):
            chronological_split([(1, "a"), (1, "b")])
        self.assertEqual(len(chronological_split([(1, "a"), (2, "b"), (3, "c"), (4, "d"), (5, "e")]).train), 3)

if __name__ == "__main__":
    unittest.main()
