"""Lexical retrieval test double with source attribution.

NOTE: This module is a deterministic lexical test double using Python's
standard library only. It is NOT a production vector search or semantic
embedding retriever.
"""

from __future__ import annotations

from collections.abc import Mapping
import sys

DEFAULT_DOCUMENTS: dict[str, str] = {
    "A": "red apple",
    "B": "green apple",
    "C": "blue sky",
}


def normalize_words(text: str) -> set[str]:
    """Return a normalized lowercase word set from a string.

    Raises:
        TypeError: If ``text`` is not a ``str``.
    """
    if not isinstance(text, str):
        raise TypeError(f"Expected str, got {type(text).__name__}")
    return set(text.lower().split())


def retrieve(
    query: str,
    documents: Mapping[str, str] | None = None,
) -> list[tuple[str, int]]:
    """Retrieve matching document IDs and lexical overlap scores.

    This is a lexical test double (not production vector search). It normalizes
    both the query and each document into lowercase word sets, scores each
    document by word-set overlap count, excludes zero-overlap documents, and
    ranks results by descending score with alphabetical document ID tie-breaking.

    Args:
        query: Input query string.
        documents: Optional mapping of document ID to document text. Defaults to
            ``DEFAULT_DOCUMENTS`` (A='red apple', B='green apple', C='blue sky').

    Returns:
        List of ``(doc_id, score)`` tuples sorted by ``(-score, doc_id)``.
        Returns an empty list when no documents match or the query has no tokens.

    Raises:
        TypeError: If ``query`` is not a ``str``, or if ``documents`` is not a
            mapping of ``str`` IDs to ``str`` texts.
    """
    query_words = normalize_words(query)
    corpus = DEFAULT_DOCUMENTS if documents is None else documents

    if not isinstance(corpus, Mapping):
        raise TypeError(f"Expected Mapping for documents, got {type(corpus).__name__}")

    if not query_words:
        # Validate corpus types even when the query is empty/whitespace.
        for doc_id, text in corpus.items():
            if not isinstance(doc_id, str) or not isinstance(text, str):
                raise TypeError("Document IDs and texts must be str")
        return []

    scored: list[tuple[str, int]] = []
    for doc_id, text in corpus.items():
        if not isinstance(doc_id, str):
            raise TypeError(f"Expected str document ID, got {type(doc_id).__name__}")
        doc_words = normalize_words(text)
        overlap = len(query_words & doc_words)
        if overlap > 0:
            scored.append((doc_id, overlap))

    scored.sort(key=lambda item: (-item[1], item[0]))
    return scored


def main(argv: list[str] | None = None) -> int:
    """Run a CLI demonstration of the lexical retrieval test double."""
    args = sys.argv[1:] if argv is None else argv
    queries = args if args else ["red apple", "ocean"]

    print("Lexical Retrieval Test Double (not production vector search)")
    print(f"Fixture: {DEFAULT_DOCUMENTS}")
    for query in queries:
        results = retrieve(query)
        print(f"Query: {query!r} -> {results}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
