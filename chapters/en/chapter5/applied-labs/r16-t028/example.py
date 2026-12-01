"""Streaming JSONL category aggregator with bounded state and error recovery.

Illustrates Chapter 5, Section 4 ("Big data? Datasets to the rescue!") using
Python's standard library: reads a JSONL line stream one record at a time with
bounded per-category state, reports malformed or missing-data lines with their
1-based line numbers, and recovers on subsequent valid records.

All inputs are small deterministic local fixtures; no Hugging Face datasets
download, model, GPU, or network service is used.
"""

from __future__ import annotations

import json
from typing import Any, Iterable

NORMAL_JSONL_LINES: tuple[str, ...] = (
    '{"category": "A", "text": "record 1"}',
    '{"category": "B", "text": "record 2"}',
    '{"category": "A", "text": "record 3"}',
    '{"category": "C", "text": "record 4"}',
)

FAILURE_AND_RECOVERY_LINES: tuple[str, ...] = (
    '{"category": "A", "text": "valid before error"}',
    "{malformed json line",
    '{"text": "missing category field"}',
    '{"category": "B", "text": "recovered valid record"}',
    '{"category": "A", "text": "recovered second A"}',
)


class StreamingRecordError(ValueError):
    """Raised in strict mode when a streamed JSONL line is malformed or incomplete."""


def _parse_category_record(raw_line: str, line_no: int) -> str:
    try:
        parsed = json.loads(raw_line)
    except json.JSONDecodeError as exc:
        raise StreamingRecordError(f"line {line_no}: malformed JSON ({exc.msg})") from exc

    if not isinstance(parsed, dict):
        raise StreamingRecordError(
            f"line {line_no}: expected JSON object, got {type(parsed).__name__}"
        )

    category = parsed.get("category")
    if not isinstance(category, str) or not category.strip():
        raise StreamingRecordError(
            f"line {line_no}: missing or non-string required field 'category'"
        )
    return category.strip()


def stream_count_categories(
    lines: Iterable[str],
    *,
    strict: bool = False,
) -> dict[str, Any]:
    """Stream JSONL lines one at a time and count categories with bounded state.

    When ``strict`` is False (default), malformed or missing-category lines are
    recorded with their line number and explanation, and streaming continues to
    recover on subsequent valid records.
    """
    counts: dict[str, int] = {}
    errors: list[dict[str, Any]] = []
    lines_seen = 0
    valid_records = 0

    for line_no, raw_line in enumerate(lines, start=1):
        lines_seen += 1
        if not isinstance(raw_line, str):
            err_msg = f"line {line_no}: expected str line, got {type(raw_line).__name__}"
            if strict:
                raise StreamingRecordError(err_msg)
            errors.append({"line": line_no, "error": err_msg, "recovered": True})
            continue

        stripped = raw_line.strip()
        if not stripped:
            continue

        try:
            category = _parse_category_record(stripped, line_no)
        except StreamingRecordError as exc:
            if strict:
                raise
            errors.append({"line": line_no, "error": str(exc), "recovered": True})
            continue

        counts[category] = counts.get(category, 0) + 1
        valid_records += 1

    return {
        "counts": dict(sorted(counts.items())),
        "errors": errors,
        "lines_seen": lines_seen,
        "valid_records": valid_records,
    }


def run_fixture() -> dict[str, Any]:
    """Run normal (A,B,A,C), empty ({}), and failure-with-recovery scenarios."""
    normal = stream_count_categories(iter(NORMAL_JSONL_LINES))
    empty = stream_count_categories(iter(()))
    recovery = stream_count_categories(iter(FAILURE_AND_RECOVERY_LINES))

    return {
        "simulated_local_only": True,
        "normal_stream": normal,
        "empty_stream": empty,
        "failure_and_recovery_stream": recovery,
    }


if __name__ == "__main__":
    print(json.dumps(run_fixture(), indent=2))
