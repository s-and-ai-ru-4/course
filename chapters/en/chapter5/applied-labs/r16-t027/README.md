# R16-T027: Dataset Manifest Validation (Worked Example with Checks)

This applied lab accompanies [Chapter 5, Section 5 (`chapters/en/chapter5/5.mdx`)](../../../5.mdx#applied-lab-r16-t027) and provides a worked input-to-output example for validating a local two-split (`train`/`validation`) JSONL dataset manifest.

## Lesson Alignment

- **Concept illustrated:** Chapter 5.5 creates a GitHub issues JSONL corpus (`id`, text fields, and `labels`), loads it with `datasets`, and emphasizes preserving raw provenance and identifiers before sharing. This lab models the local pre-upload validation step: enforcing required `id`, `text`, and `label` fields on every JSONL line and rejecting duplicate IDs across `train` and `validation` splits to prevent train/validation leakage.
- **Worked example as regression test:** `example.py` publishes `WORKED_VALID_FIXTURE`, `WORKED_MISSING_LABEL_FIXTURE`, and `WORKED_DUPLICATE_ID_FIXTURE`, and `test_example.py` executes `run_worked_example()` directly as a regression test.

## Worked Input-to-Output Explanation

1. **Valid two-split fixture (`WORKED_VALID_FIXTURE`):**
   - `train` line 1: `{"id": "iss-101", "text": "Crash when loading local JSONL", "label": "bug"}`
   - `train` line 2: `{"id": "iss-102", "text": "Document split manifest schema", "label": "docs"}`
   - `validation` line 1: `{"id": "iss-103", "text": "Support custom token header", "label": "enhancement"}`
   - **Output:** `valid: true`, `total_records: 3`, `unique_ids: 3`, `train.count: 2`, `validation.count: 1`.
2. **Missing label fixture (`WORKED_MISSING_LABEL_FIXTURE`):**
   - `train` line 2 omits `"label"`: `{"id": "iss-102", "text": "Document split manifest schema"}`
   - **Output:** raises `ManifestValidationError`: `"train line 2: missing required field 'label'"`.
3. **Duplicate cross-split ID fixture (`WORKED_DUPLICATE_ID_FIXTURE`):**
   - `train` line 1 and `validation` line 1 both use `"id": "iss-101"`.
   - **Output:** raises `ManifestValidationError`: `"validation line 1: duplicate id 'iss-101' (already seen in train line 1)"`.

## Scope and Limitations

- Uses Python 3 standard library only with small deterministic local fixtures (no GitHub REST API calls, no Hugging Face Hub `push_to_hub`, no `datasets`/`pandas` dependency, no model download, and no GPU).
- Simplifications stop at single-label string validation (`id`, `text`, `label`) across `train` and `validation` splits rather than full multi-label GitHub issue schemas, Arrow caching, or dataset card YAML tagging.

## Prerequisites

- Python 3 (standard library only)

## Invocation

```bash
python3 chapters/en/chapter5/applied-labs/r16-t027/example.py
python3 -m unittest discover -s chapters/en/chapter5/applied-labs/r16-t027 -p "test_*.py"
python3 work/R16-T027/run_checks.py
```
