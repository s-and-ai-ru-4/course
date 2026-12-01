"""Regression and unit tests for local JSONL dataset manifest validation."""

from __future__ import annotations

import copy
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))

from example import (  # noqa: E402
    WORKED_DUPLICATE_ID_FIXTURE,
    WORKED_MISSING_LABEL_FIXTURE,
    WORKED_VALID_FIXTURE,
    ManifestValidationError,
    run_worked_example,
    validate_jsonl_manifest,
    validate_manifest_file,
)


class DatasetManifestValidationTests(unittest.TestCase):
    """Test worked example regression, normal, boundary, failure, and tamper cases."""

    def test_worked_example_regression(self) -> None:
        output = run_worked_example()
        self.assertTrue(output["simulated_local_only"])
        self.assertEqual(
            output["valid_two_split"],
            {
                "valid": True,
                "splits": {
                    "train": {
                        "count": 2,
                        "ids": ["iss-101", "iss-102"],
                        "labels": {"bug": 1, "docs": 1},
                    },
                    "validation": {
                        "count": 1,
                        "ids": ["iss-103"],
                        "labels": {"enhancement": 1},
                    },
                },
                "total_records": 3,
                "unique_ids": 3,
            },
        )
        self.assertEqual(
            output["missing_label_failure"]["error"],
            "train line 2: missing required field 'label'",
        )
        self.assertEqual(
            output["duplicate_id_failure"]["error"],
            "validation line 1: duplicate id 'iss-101' (already seen in train line 1)",
        )

    def test_normal_two_split_manifest_file_on_disk_passes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            root = Path(tmp_dir)
            (root / "train.jsonl").write_text(
                "\n".join(WORKED_VALID_FIXTURE["train"]) + "\n", encoding="utf-8"
            )
            (root / "validation.jsonl").write_text(
                "\n".join(WORKED_VALID_FIXTURE["validation"]) + "\n", encoding="utf-8"
            )
            manifest_path = root / "manifest.json"
            manifest_path.write_text(
                json.dumps({"splits": {"train": "train.jsonl", "validation": "validation.jsonl"}}),
                encoding="utf-8",
            )

            report = validate_manifest_file(manifest_path)
            self.assertTrue(report["valid"])
            self.assertEqual(report["total_records"], 3)
            self.assertEqual(report["unique_ids"], 3)

    def test_failure_missing_label_reports_line_number(self) -> None:
        with self.assertRaises(ManifestValidationError) as ctx:
            validate_jsonl_manifest(WORKED_MISSING_LABEL_FIXTURE)
        self.assertIn("train line 2", str(ctx.exception))
        self.assertIn("label", str(ctx.exception))

    def test_failure_duplicate_ids_across_splits(self) -> None:
        with self.assertRaises(ManifestValidationError) as ctx:
            validate_jsonl_manifest(WORKED_DUPLICATE_ID_FIXTURE)
        self.assertIn("duplicate id 'iss-101'", str(ctx.exception))
        self.assertIn("validation line 1", str(ctx.exception))
        self.assertIn("train line 1", str(ctx.exception))

    def test_boundary_empty_split_missing_split_and_invalid_json(self) -> None:
        with self.assertRaises(ManifestValidationError):
            validate_jsonl_manifest({"train": [], "validation": WORKED_VALID_FIXTURE["validation"]})

        with self.assertRaises(ManifestValidationError):
            validate_jsonl_manifest({"train": WORKED_VALID_FIXTURE["train"]})

        with self.assertRaises(ManifestValidationError) as ctx:
            validate_jsonl_manifest(
                {
                    "train": ['{"id": "1", "text": "ok", "label": "bug"}'],
                    "validation": ["{not valid json}"],
                }
            )
        self.assertIn("validation line 1", str(ctx.exception))

        # Integer vs string ID collision across splits must also fail.
        with self.assertRaises(ManifestValidationError):
            validate_jsonl_manifest(
                {
                    "train": ['{"id": 101, "text": "row a", "label": "bug"}'],
                    "validation": ['{"id": "101", "text": "row b", "label": "docs"}'],
                }
            )

    def test_deliberate_wrong_result_causes_assertion_failure(self) -> None:
        report = validate_jsonl_manifest(WORKED_VALID_FIXTURE)
        tampered = copy.deepcopy(report)
        tampered["total_records"] = 99
        with self.assertRaises(AssertionError):
            self.assertEqual(tampered["total_records"], 3)


if __name__ == "__main__":
    unittest.main()
