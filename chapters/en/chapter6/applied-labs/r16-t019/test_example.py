import unittest
from example import count_pairs, apply_merge, top_pair, evaluate, CONFIGS


class Normal(unittest.TestCase):
    def test_contract(self):
        self.assertEqual(apply_merge(list("lower"), ("l", "o")), ["lo", "w", "e", "r"])

    def test_unmatched_stays(self):
        self.assertEqual(apply_merge(list("wer"), ("l", "o")), ["w", "e", "r"])

    def test_counts(self):
        c = count_pairs([list("lower"), list("lowest")])
        self.assertEqual(c[("l", "o")], 2)
        self.assertEqual(c[("e", "r")], 1)

    def test_order_preserved(self):
        self.assertEqual(apply_merge(list("lolol"), ("l", "o")), ["lo", "lo", "l"])

    def test_comparison_configs(self):
        got = {n: evaluate(k) for n, k in CONFIGS.items()}
        self.assertEqual(got["small"]["tokens_before"], 5)
        self.assertEqual(got["small"]["tokens_after"], 4)
        self.assertEqual(got["medium"]["pair"], ("w", "e"))
        self.assertEqual(got["medium"]["pair_count"], 3)
        self.assertEqual(got["medium"]["tokens_after"], 21 - 3)
        # reduction ratio stabilises while scan work grows linearly
        self.assertEqual(got["large"]["pairs_scanned"], 4 * got["medium"]["pairs_scanned"])
        self.assertEqual(got["large"]["reduction"], got["medium"]["reduction"])


class Boundary(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(apply_merge([], ("a", "b")), [])
        self.assertEqual(len(count_pairs([[]])), 0)

    def test_single_token(self):
        self.assertEqual(apply_merge(["a"], ("a", "a")), ["a"])

    def test_overlap(self):
        self.assertEqual(count_pairs([list("aaa")])[("a", "a")], 2)
        self.assertEqual(apply_merge(list("aaa"), ("a", "a")), ["aa", "a"])
        self.assertEqual(apply_merge(list("aaaa"), ("a", "a")), ["aa", "aa"])


class Failure(unittest.TestCase):
    def test_bad_pair(self):
        with self.assertRaises(ValueError):
            apply_merge(list("ab"), ("a",))

    def test_bad_tokens(self):
        with self.assertRaises(ValueError):
            apply_merge("ab", ("a", "b"))
        with self.assertRaises(ValueError):
            count_pairs([["a", ""]])

    def test_no_pairs(self):
        with self.assertRaises(ValueError):
            top_pair(count_pairs([["a"]]))


if __name__ == "__main__":
    unittest.main()
