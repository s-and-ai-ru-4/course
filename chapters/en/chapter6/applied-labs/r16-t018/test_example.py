
import unittest

from example import tokenize_word


class TestWordPiece(unittest.TestCase):

    def setUp(self):
        self.vocab = {"play", "##ing", "cat"}

    def test_playing(self):
        self.assertEqual(
            tokenize_word("playing", self.vocab),
            ["play", "##ing"]
        )

    def test_cat(self):
        self.assertEqual(
            tokenize_word("cat", self.vocab),
            ["cat"]
        )

    def test_unknown_word(self):
        self.assertEqual(
            tokenize_word("dog", self.vocab),
            ["[UNK]"]
        )

    def test_missing_vocabulary(self):
        with self.assertRaisesRegex(
            ValueError, "Vocabulary is missing."
        ):
            tokenize_word("playing", None)

    def test_recovery_after_error(self):
        with self.assertRaises(ValueError):
            tokenize_word("playing", None)

        result = tokenize_word("playing", self.vocab)

        self.assertEqual(result, ["play", "##ing"])


if __name__ == "__main__":
    unittest.main()
