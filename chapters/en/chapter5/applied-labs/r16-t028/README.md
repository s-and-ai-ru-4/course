# R16-T028: Streaming Aggregation (Failure and Recovery Example)

This applied lab accompanies [Chapter 5, Section 4 (`chapters/en/chapter5/4.mdx`)](../../../4.mdx#applied-lab-r16-t028) and demonstrates streaming JSONL aggregation with bounded state, line-numbered error reporting, and recovery on subsequent valid records.

## Lesson Alignment

- **Concept illustrated:** Chapter 5.4 demonstrates streaming datasets so records are read one entry at a time without materializing the full corpus in RAM. `stream_count_categories(lines)` consumes any line iterator sequentially, keeping only a bounded category count dictionary (`counts`) and recorded error entries (`errors`) in memory.
- **Failure and recovery:** In `FAILURE_AND_RECOVERY_LINES`, line 2 contains malformed JSON (`{malformed json line`) and line 3 omits the required `"category"` key (`{"text": "missing category field"}`). Both errors are recorded with their 1-based line numbers (`line: 2`, `line: 3`) and explanations, and the aggregator recovers on lines 4 and 5 (`"B"`, `"A"`), yielding `{"A": 2, "B": 1}`.

## Scope and Limitations

- Uses Python 3 standard library only with small deterministic local fixtures (no Hugging Face `datasets` streaming download, `zstandard`/`pyarrow`, model download, GPU, or network service is used).
- Simplifications stop at uncompressed line-by-line JSONL records with a `"category"` string field rather than `.jsonl.zst` network decompression, Arrow memory mapping, or `IterableDataset.shuffle` buffers.

## Prerequisites

- Python 3 (standard library only)

## Invocation

```bash
python3 chapters/en/chapter5/applied-labs/r16-t028/example.py
python3 -m unittest discover -s chapters/en/chapter5/applied-labs/r16-t028 -p "test_*.py"
python3 work/R16-T028/run_checks.py
```

## Expected Fixture and Output

- **Normal (`A, B, A, C`):** `"counts": {"A": 2, "B": 1, "C": 1}`, `"errors": []`.
- **Empty input (`""` / `iter(())`):** `"counts": {}`, `"errors": []`, `"valid_records": 0`.
- **Failure & recovery (`A`, malformed JSON, missing `category`, `B`, `A`):** `"counts": {"A": 2, "B": 1}`, `"errors"` reports line `2` (`malformed JSON`) and line `3` (`missing or non-string required field 'category'`) with `"recovered": true`.
