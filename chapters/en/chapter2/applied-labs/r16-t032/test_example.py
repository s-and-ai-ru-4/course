"""Unit tests for the R16-T032 lexical retrieval test double."""

from __future__ import annotations

import unittest

try:
    from .example import DEFAULT_DOCUMENTS, normalize_words, retrieve
except ImportError:
    from example import DEFAULT_DOCUMENTS, normalize_words, retrieve


class TestLexicalRetriever(unittest.TestCase):
    """Boundary and ranking tests for the lexical retrieval test double."""

    def test_red_apple_ranks_a_before_b(self) -> None:
        results = retrieve("red apple")
        self.assertEqual(results, [("A", 2), ("B", 1)])
        self.assertEqual(results[0][0], "A")
        self.assertEqual(results[1][0], "B")

    def test_no_match_returns_empty(self) -> None:
        self.assertEqual(retrieve("ocean"), [])

    def test_single_word_query(self) -> None:
        self.assertEqual(retrieve("sky"), [("C", 1)])
        self.assertEqual(retrieve("red"), [("A", 1)])

    def test_empty_query_returns_empty(self) -> None:
        self.assertEqual(retrieve(""), [])

    def test_whitespace_only_query_returns_empty(self) -> None:
        self.assertEqual(retrieve("   \t\n  "), [])

    def test_uppercase_and_mixed_case_normalization(self) -> None:
        self.assertEqual(retrieve("RED APPLE"), [("A", 2), ("B", 1)])
        self.assertEqual(retrieve("Blue SKY"), [("C", 2)])

    def test_tie_breaking_alphabetical_by_doc_id(self) -> None:
        # Default fixture: "apple" matches A and B with score 1 each.
        self.assertEqual(retrieve("apple"), [("A", 1), ("B", 1)])

        # Custom corpus with reversed insertion order still breaks ties alphabetically.
        custom_docs = {
            "doc-z": "alpha beta",
            "doc-a": "alpha gamma",
            "doc-m": "alpha delta",
        }
        self.assertEqual(
            retrieve("alpha", documents=custom_docs),
            [("doc-a", 1), ("doc-m", 1), ("doc-z", 1)],
        )

    def test_duplicate_query_words_use_set_overlap(self) -> None:
        self.assertEqual(retrieve("red red apple"), [("A", 2), ("B", 1)])

    def test_invalid_query_types_raise_type_error(self) -> None:
        for bad_query in (None, 123, ["red", "apple"], {"query": "red"}):
            with self.subTest(bad_query=bad_query):
                with self.assertRaises(TypeError):
                    retrieve(bad_query)  # type: ignore[arg-type]

    def test_invalid_documents_types_raise_type_error(self) -> None:
        with self.assertRaises(TypeError):
            retrieve("red", documents=["red apple"])  # type: ignore[arg-type]
        with self.assertRaises(TypeError):
            retrieve("red", documents={1: "red apple"})  # type: ignore[dict-item]
        with self.assertRaises(TypeError):
            retrieve("red", documents={"A": 123})  # type: ignore[dict-item]
        with self.assertRaises(TypeError):
            retrieve("", documents={"A": 123})  # type: ignore[dict-item]

    def test_normalize_words_invalid_type(self) -> None:
        with self.assertRaises(TypeError):
            normalize_words(42)  # type: ignore[arg-type]

    def test_default_fixture_shape(self) -> None:
        self.assertEqual(
            DEFAULT_DOCUMENTS,
            {"A": "red apple", "B": "green apple", "C": "blue sky"},
        )


if __name__ == "__main__":
    unittest.main()
