"""Unit tests for streaming JSONL category aggregation and error recovery."""

from __future__ import annotations

import io
import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))

from example import (  # noqa: E402
    FAILURE_AND_RECOVERY_LINES,
    NORMAL_JSONL_LINES,
    StreamingRecordError,
    run_fixture,
    stream_count_categories,
)


class StreamingAggregationTests(unittest.TestCase):
    """Test normal streaming, empty boundary, single-pass iteration, and recovery."""

    def test_normal_abac_counts(self) -> None:
        result = stream_count_categories(iter(NORMAL_JSONL_LINES))
        self.assertEqual(result["counts"], {"A": 2, "B": 1, "C": 1})
        self.assertEqual(result["errors"], [])
        self.assertEqual(result["valid_records"], 4)

    def test_boundary_empty_and_whitespace_only_input_gives_empty_dict(self) -> None:
        empty_io = io.StringIO("")
        result_empty = stream_count_categories(empty_io)
        self.assertEqual(result_empty["counts"], {})
        self.assertEqual(result_empty["errors"], [])
        self.assertEqual(result_empty["valid_records"], 0)

        whitespace_io = io.StringIO("\n   \n\t\n")
        result_ws = stream_count_categories(whitespace_io)
        self.assertEqual(result_ws["counts"], {})
        self.assertEqual(result_ws["errors"], [])

    def test_streaming_single_pass_generator_without_materializing_input(self) -> None:
        yielded: list[int] = []

        def lazy_stream():
            for idx, line in enumerate(NORMAL_JSONL_LINES, start=1):
                yielded.append(idx)
                yield line

        result = stream_count_categories(lazy_stream())
        self.assertEqual(yielded, [1, 2, 3, 4])
        self.assertEqual(result["counts"], {"A": 2, "B": 1, "C": 1})

    def test_failure_reports_line_numbers_and_recovers_on_next_valid_input(self) -> None:
        result = stream_count_categories(iter(FAILURE_AND_RECOVERY_LINES))
        self.assertEqual(result["counts"], {"A": 2, "B": 1})
        self.assertEqual(result["valid_records"], 3)
        self.assertEqual(len(result["errors"]), 2)

        first_err, second_err = result["errors"]
        self.assertEqual(first_err["line"], 2)
        self.assertIn("line 2", first_err["error"])
        self.assertIn("malformed JSON", first_err["error"])
        self.assertTrue(first_err["recovered"])

        self.assertEqual(second_err["line"], 3)
        self.assertIn("line 3", second_err["error"])
        self.assertIn("category", second_err["error"])
        self.assertTrue(second_err["recovered"])

    def test_strict_mode_raises_with_line_number_and_wrong_result_fails(self) -> None:
        with self.assertRaises(StreamingRecordError) as ctx:
            stream_count_categories(iter(FAILURE_AND_RECOVERY_LINES), strict=True)
        self.assertIn("line 2", str(ctx.exception))

        fixture = run_fixture()
        with self.assertRaises(AssertionError):
            self.assertEqual(fixture["normal_stream"]["counts"], {"A": 99})


if __name__ == "__main__":
    unittest.main()
