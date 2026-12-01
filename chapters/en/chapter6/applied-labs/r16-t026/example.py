"""Local whitespace normalization with original character-span offset mapping.

Illustrates Chapter 6, Section 4 ("Normalization and pre-tokenization") using
a deterministic Python standard-library implementation. It first defines a
monolithic baseline (`normalize_with_offsets_baseline`) and then extracts one
named responsibility (`scan_whitespace_spans`) into `normalize_with_offsets`
while preserving the exact output contract.

All inputs and fixtures are local; no Hugging Face tokenizers download,
pretrained model, GPU, or network service is used.
"""

from __future__ import annotations

import json
from typing import Any, Mapping

DEFAULT_FIXTURE_TEXT = "  red   apple "


def _validate_text(text: Any) -> str:
    if not isinstance(text, str):
        raise TypeError(f"Expected str input, got {type(text).__name__}")
    return text


def normalize_with_offsets_baseline(text: str) -> dict[str, Any]:
    """Baseline implementation: scan tokens, spans, and normalized text in one function."""
    _validate_text(text)

    tokens: list[dict[str, Any]] = []
    words: list[str] = []
    start: int | None = None

    for idx, ch in enumerate(text):
        if ch.isspace():
            if start is not None:
                word = text[start:idx]
                words.append(word)
                tokens.append({"token": word, "span": [start, idx], "slice": text[start:idx]})
                start = None
        elif start is None:
            start = idx

    if start is not None:
        end = len(text)
        word = text[start:end]
        words.append(word)
        tokens.append({"token": word, "span": [start, end], "slice": text[start:end]})

    return {
        "original": text,
        "normalized": " ".join(words),
        "tokens": tokens,
    }


def scan_whitespace_spans(text: str) -> list[tuple[str, tuple[int, int]]]:
    """Extracted named responsibility: scan non-whitespace tokens with [start, end) spans."""
    _validate_text(text)

    spans: list[tuple[str, tuple[int, int]]] = []
    start: int | None = None

    for idx, ch in enumerate(text):
        if ch.isspace():
            if start is not None:
                spans.append((text[start:idx], (start, idx)))
                start = None
        elif start is None:
            start = idx

    if start is not None:
        end = len(text)
        spans.append((text[start:end], (start, end)))

    return spans


def normalize_with_offsets(text: str) -> dict[str, Any]:
    """Refactored implementation delegating span extraction to `scan_whitespace_spans`."""
    span_items = scan_whitespace_spans(text)
    return {
        "original": text,
        "normalized": " ".join(word for word, _ in span_items),
        "tokens": [
            {
                "token": word,
                "span": [start, end],
                "slice": text[start:end],
            }
            for word, (start, end) in span_items
        ],
    }


def assert_contract_and_equivalence(
    baseline: Mapping[str, Any],
    refactored: Mapping[str, Any],
) -> None:
    """Assert before/after equivalence and verify original slice recovery."""
    if baseline != refactored:
        raise AssertionError(
            f"Before/after contract mismatch:\nbaseline={baseline!r}\nrefactored={refactored!r}"
        )

    original = refactored.get("original")
    if not isinstance(original, str):
        raise AssertionError(f"Expected str 'original', got {original!r}")

    tokens = refactored.get("tokens")
    if not isinstance(tokens, list):
        raise AssertionError(f"Expected list 'tokens', got {tokens!r}")

    prev_end = 0
    recovered_words: list[str] = []
    for entry in tokens:
        token = entry.get("token")
        span = entry.get("span")
        slice_val = entry.get("slice")
        if not isinstance(span, list) or len(span) != 2:
            raise AssertionError(f"Invalid span format: {span!r}")
        start, end = span
        if not (0 <= prev_end <= start < end <= len(original)):
            raise AssertionError(
                f"Span [{start}, {end}) out of bounds or overlapping (prev_end={prev_end}, len={len(original)})"
            )
        if original[start:end] != token or slice_val != token:
            raise AssertionError(
                f"Slice recovery failed for {token!r}: original[{start}:{end}]={original[start:end]!r}, slice={slice_val!r}"
            )
        prev_end = end
        recovered_words.append(token)

    expected_normalized = " ".join(recovered_words)
    if refactored.get("normalized") != expected_normalized:
        raise AssertionError(
            f"Normalized string {refactored.get('normalized')!r} != {expected_normalized!r}"
        )


def run_fixture(text: str = DEFAULT_FIXTURE_TEXT) -> dict[str, Any]:
    """Run baseline and refactored normalizers on the fixture and prove equivalence."""
    baseline = normalize_with_offsets_baseline(text)
    refactored = normalize_with_offsets(text)
    assert_contract_and_equivalence(baseline, refactored)
    return {
        "simulated_local_only": True,
        "fixture_input": text,
        "before_baseline": baseline,
        "after_refactored": refactored,
        "equivalent": baseline == refactored,
    }


if __name__ == "__main__":
    print(json.dumps(run_fixture(), indent=2))
