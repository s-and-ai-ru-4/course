"""Local JSONL dataset and train/validation manifest validator.

Illustrates Chapter 5, Section 5 ("Creating your own dataset") using small
deterministic local fixtures in Python's standard library: validates required
`id`, `text`, and `label` fields per JSONL line and enforces global ID uniqueness
across `train` and `validation` splits.

No Hugging Face Hub download, GitHub API call, model, GPU, or network service
is used; all fixtures run locally.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Mapping, Sequence

REQUIRED_FIELDS: tuple[str, ...] = ("id", "text", "label")
REQUIRED_SPLITS: tuple[str, ...] = ("train", "validation")


class ManifestValidationError(ValueError):
    """Raised when a dataset manifest or JSONL line violates schema or ID rules."""


WORKED_VALID_FIXTURE: dict[str, list[str]] = {
    "train": [
        '{"id": "iss-101", "text": "Crash when loading local JSONL", "label": "bug"}',
        '{"id": "iss-102", "text": "Document split manifest schema", "label": "docs"}',
    ],
    "validation": [
        '{"id": "iss-103", "text": "Support custom token header", "label": "enhancement"}',
    ],
}

WORKED_MISSING_LABEL_FIXTURE: dict[str, list[str]] = {
    "train": [
        '{"id": "iss-101", "text": "Crash when loading local JSONL", "label": "bug"}',
        '{"id": "iss-102", "text": "Document split manifest schema"}',
    ],
    "validation": [
        '{"id": "iss-103", "text": "Support custom token header", "label": "enhancement"}',
    ],
}

WORKED_DUPLICATE_ID_FIXTURE: dict[str, list[str]] = {
    "train": [
        '{"id": "iss-101", "text": "Crash when loading local JSONL", "label": "bug"}',
    ],
    "validation": [
        '{"id": "iss-101", "text": "Leakage copy across split", "label": "bug"}',
    ],
}


def _normalize_required_value(record: Mapping[str, Any], field: str, split: str, line_no: int) -> str:
    if field not in record or record[field] is None:
        raise ManifestValidationError(
            f"{split} line {line_no}: missing required field '{field}'"
        )
    value = record[field]
    if isinstance(value, bool):
        raise ManifestValidationError(
            f"{split} line {line_no}: field '{field}' must not be a boolean"
        )
    if isinstance(value, str):
        cleaned = value.strip()
        if not cleaned:
            raise ManifestValidationError(
                f"{split} line {line_no}: required field '{field}' must be non-empty"
            )
        return cleaned
    if field == "id" and isinstance(value, int):
        return str(value)
    raise ManifestValidationError(
        f"{split} line {line_no}: field '{field}' has unsupported type {type(value).__name__}"
    )


def validate_jsonl_manifest(splits_jsonl: Mapping[str, Sequence[str]]) -> dict[str, Any]:
    """Validate train/validation JSONL lines for schema and cross-split ID uniqueness."""
    if not isinstance(splits_jsonl, Mapping):
        raise ManifestValidationError("Manifest splits must be a mapping.")

    for split in REQUIRED_SPLITS:
        if split not in splits_jsonl:
            raise ManifestValidationError(f"Manifest is missing required split '{split}'.")

    seen_ids: dict[str, tuple[str, int]] = {}
    split_summaries: dict[str, dict[str, Any]] = {}
    total_records = 0

    for split in REQUIRED_SPLITS:
        lines = splits_jsonl[split]
        if isinstance(lines, (str, bytes)) or not isinstance(lines, Sequence):
            raise ManifestValidationError(f"Split '{split}' must be a sequence of JSONL lines.")
        if len(lines) == 0:
            raise ManifestValidationError(f"Split '{split}' must contain at least one record.")

        ids_in_split: list[str] = []
        label_counts: dict[str, int] = {}

        for line_no, raw_line in enumerate(lines, start=1):
            if not isinstance(raw_line, str) or not raw_line.strip():
                raise ManifestValidationError(f"{split} line {line_no}: empty or non-string JSONL line")
            try:
                parsed = json.loads(raw_line)
            except json.JSONDecodeError as exc:
                raise ManifestValidationError(
                    f"{split} line {line_no}: invalid JSON ({exc.msg})"
                ) from exc

            if not isinstance(parsed, dict):
                raise ManifestValidationError(
                    f"{split} line {line_no}: expected JSON object, got {type(parsed).__name__}"
                )

            rec_id = _normalize_required_value(parsed, "id", split, line_no)
            _normalize_required_value(parsed, "text", split, line_no)
            label = _normalize_required_value(parsed, "label", split, line_no)

            if rec_id in seen_ids:
                prev_split, prev_line = seen_ids[rec_id]
                raise ManifestValidationError(
                    f"{split} line {line_no}: duplicate id {rec_id!r} "
                    f"(already seen in {prev_split} line {prev_line})"
                )

            seen_ids[rec_id] = (split, line_no)
            ids_in_split.append(rec_id)
            label_counts[label] = label_counts.get(label, 0) + 1
            total_records += 1

        split_summaries[split] = {
            "count": len(ids_in_split),
            "ids": ids_in_split,
            "labels": dict(sorted(label_counts.items())),
        }

    return {
        "valid": True,
        "splits": split_summaries,
        "total_records": total_records,
        "unique_ids": len(seen_ids),
    }


def validate_manifest_file(manifest_path: Path) -> dict[str, Any]:
    """Load a local JSON manifest file pointing to train/validation JSONL files and validate."""
    manifest_data = json.loads(manifest_path.read_text(encoding="utf-8"))
    if not isinstance(manifest_data, dict) or not isinstance(manifest_data.get("splits"), dict):
        raise ManifestValidationError("Manifest file must contain a 'splits' object.")

    base_dir = manifest_path.parent
    splits_jsonl: dict[str, list[str]] = {}
    for split in REQUIRED_SPLITS:
        if split not in manifest_data["splits"]:
            raise ManifestValidationError(f"Manifest is missing required split '{split}'.")
        rel_path = manifest_data["splits"][split]
        if not isinstance(rel_path, str) or not rel_path.strip():
            raise ManifestValidationError(f"Manifest split '{split}' path must be a non-empty string.")
        jsonl_path = (base_dir / rel_path).resolve()
        if not jsonl_path.is_file():
            raise ManifestValidationError(f"Split '{split}' file not found: {rel_path}")
        splits_jsonl[split] = jsonl_path.read_text(encoding="utf-8").splitlines()

    return validate_jsonl_manifest(splits_jsonl)


def run_worked_example() -> dict[str, Any]:
    """Run the published valid, missing-label, and duplicate-ID worked scenarios."""
    valid_report = validate_jsonl_manifest(WORKED_VALID_FIXTURE)

    try:
        validate_jsonl_manifest(WORKED_MISSING_LABEL_FIXTURE)
        raise AssertionError("Expected missing-label fixture to fail")
    except ManifestValidationError as exc:
        missing_label_error = str(exc)

    try:
        validate_jsonl_manifest(WORKED_DUPLICATE_ID_FIXTURE)
        raise AssertionError("Expected duplicate-ID fixture to fail")
    except ManifestValidationError as exc:
        duplicate_id_error = str(exc)

    return {
        "simulated_local_only": True,
        "valid_two_split": valid_report,
        "missing_label_failure": {
            "failed": True,
            "error": missing_label_error,
        },
        "duplicate_id_failure": {
            "failed": True,
            "error": duplicate_id_error,
        },
    }


if __name__ == "__main__":
    print(json.dumps(run_worked_example(), indent=2))
