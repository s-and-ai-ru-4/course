"""Local token-to-character alignment with half-open spans [start, end)."""

from __future__ import annotations


def validate_spans(text: str, spans: list[tuple[int, int]]) -> None:
    """Validate sorted, non-overlapping half-open spans within text bounds."""
    prev_end = 0
    for idx, (start, end) in enumerate(spans):
        if start < 0 or end > len(text) or start >= end:
            raise ValueError(f"Invalid span {idx}: [{start}, {end}) for text length {len(text)}")
        if start < prev_end:
            raise ValueError(f"Overlapping or unsorted span {idx}: [{start}, {end}) after {prev_end}")
        prev_end = end


def char_to_token_direct(text: str, spans: list[tuple[int, int]], char_idx: int) -> int | None:
    """Direct half-open interval lookup returning the matching token index or None."""
    validate_spans(text, spans)
    if char_idx < 0 or char_idx >= len(text):
        raise IndexError(f"Character index {char_idx} out of range for length {len(text)}")
    for token_idx, (start, end) in enumerate(spans):
        if start <= char_idx < end:
            return token_idx
    return None


def char_to_token_table(text: str, spans: list[tuple[int, int]]) -> list[int | None]:
    """Simpler independent per-character lookup table over the full string."""
    validate_spans(text, spans)
    lookup: list[int | None] = [None] * len(text)
    for token_idx, (start, end) in enumerate(spans):
        for pos in range(start, end):
            lookup[pos] = token_idx
    return lookup


if __name__ == "__main__":
    sample_text = "red apple"
    sample_spans = [(0, 3), (4, 9)]
    print("char 5 -> token:", char_to_token_direct(sample_text, sample_spans, 5))
    print("char 3 (space) -> token:", char_to_token_direct(sample_text, sample_spans, 3))
    print("full table:", char_to_token_table(sample_text, sample_spans))
