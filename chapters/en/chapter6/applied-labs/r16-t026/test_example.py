"""Unit tests for whitespace normalization with original character-span offsets."""

from __future__ import annotations

import copy
import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))

from example import (  # noqa: E402
    DEFAULT_FIXTURE_TEXT,
    assert_contract_and_equivalence,
    normalize_with_offsets,
    normalize_with_offsets_baseline,
    run_fixture,
    scan_whitespace_spans,
)


class NormalizationOffsetsTests(unittest.TestCase):
    """Test normal, boundary, failure, refactor equivalence, and tampering cases."""

    def test_normal_fixture_yields_exact_spans_and_equivalence(self) -> None:
        fixture = run_fixture(DEFAULT_FIXTURE_TEXT)
        self.assertTrue(fixture["equivalent"])

        after = fixture["after_refactored"]
        self.assertEqual(after["normalized"], "red apple")
        self.assertEqual(
            after["tokens"],
            [
                {"token": "red", "span": [2, 5], "slice": "red"},
                {"token": "apple", "span": [8, 13], "slice": "apple"},
            ],
        )
        self.assertEqual(DEFAULT_FIXTURE_TEXT[2:5], "red")
        self.assertEqual(DEFAULT_FIXTURE_TEXT[8:13], "apple")

    def test_extracted_scan_whitespace_spans_responsibility(self) -> None:
        self.assertEqual(
            scan_whitespace_spans(DEFAULT_FIXTURE_TEXT),
            [("red", (2, 5)), ("apple", (8, 13))],
        )

    def test_boundary_empty_whitespace_only_and_mixed_whitespace(self) -> None:
        for text, expected_norm, expected_spans in (
            ("", "", []),
            ("   \t\n  ", "", []),
            ("single", "single", [("single", [0, 6])]),
            ("a\t\nb  c", "a b c", [("a", [0, 1]), ("b", [3, 4]), ("c", [6, 7])]),
            (" café  naïve ", "café naïve", [("café", [1, 5]), ("naïve", [7, 12])]),
        ):
            baseline = normalize_with_offsets_baseline(text)
            refactored = normalize_with_offsets(text)
            assert_contract_and_equivalence(baseline, refactored)
            self.assertEqual(refactored["normalized"], expected_norm)
            self.assertEqual(
                [(item["token"], item["span"]) for item in refactored["tokens"]],
                expected_spans,
            )

    def test_failure_non_string_input_raises_type_error(self) -> None:
        for bad_input in (None, 123, ["red", "apple"]):
            with self.assertRaises(TypeError):
                normalize_with_offsets_baseline(bad_input)  # type: ignore[arg-type]
            with self.assertRaises(TypeError):
                normalize_with_offsets(bad_input)  # type: ignore[arg-type]

    def test_deliberate_wrong_span_or_mismatch_fails_equivalence_check(self) -> None:
        baseline = normalize_with_offsets_baseline(DEFAULT_FIXTURE_TEXT)
        wrong_span = copy.deepcopy(baseline)
        wrong_span["tokens"][0]["span"] = [1, 4]

        with self.assertRaises(AssertionError):
            assert_contract_and_equivalence(baseline, wrong_span)

        wrong_normalized = copy.deepcopy(baseline)
        wrong_normalized["normalized"] = "red  apple"
        with self.assertRaises(AssertionError):
            assert_contract_and_equivalence(baseline, wrong_normalized)


if __name__ == "__main__":
    unittest.main()
