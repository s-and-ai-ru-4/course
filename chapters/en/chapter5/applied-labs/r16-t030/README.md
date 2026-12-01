# R16-T030: Dataset Filtering and Column Projection — Scenario Assessment

> **Note:** `example.py` is a deterministic Python-standard-library **teaching simulation** of dataset row filtering and column projection. It does **not** load external Hugging Face `Dataset` objects or perform disk/network I/O.

## Prerequisites

- Python 3 (standard library only; no external packages or dataset downloads required)

## Invocation

Run the example script from the repository root:

```bash
python3 chapters/en/chapter5/applied-labs/r16-t030/example.py
```

Run the unit test suite in a fresh process:

```bash
python3 -m unittest discover -s chapters/en/chapter5/applied-labs/r16-t030 -p 'test_*.py'
```

## Expected Output

```text
Dataset Filtering and Column Projection (standard-library simulation)
Source records: [{'id': 'id1', 'score': 2}, {'id': 'id2', 'score': 5}, {'id': 'id3', 'score': 5}]
Filtered (score >= 5) & projected ('id'): ['id2', 'id3']
Boundary check (strict score > 5): []
```

## Applied Scenario Questions

1. **Predict output:** On `[{'id': 'id1', 'score': 2}, {'id': 'id2', 'score': 5}, {'id': 'id3', 'score': 5}]` with `score >= 5` and projection `'id'`, what is the output?
   - **Answer:** `['id2', 'id3']`.
   - **Rationale:** `id1` (`score=2`) is filtered out; `id2` and `id3` both meet `score >= 5` and remain in their original order.
   - **Executable check:** `test_q1_predict_output_inclusive_threshold` in `test_example.py`.

2. **Diagnose failure:** What goes wrong if a filter-and-project helper mutates input dictionaries in place (e.g., `del row['score']` or sorting/popping from `records`)?
   - **Answer:** Downstream callers reusing `records` lose fields or see altered row order, breaking source immutability.
   - **Rationale:** Returning a newly constructed projected list while only reading from `records` preserves the original list and every row dictionary.
   - **Executable check:** `test_q2_diagnose_failure_source_immutability_preserved` verifies `copy.deepcopy(records)` equals `records` after execution.

3. **Choose boundary policy:** For a minimum passing threshold of `5`, should the filter use `score >= 5` (inclusive) or `score > 5` (strict)?
   - **Answer:** Inclusive `score >= 5`.
   - **Rationale:** A minimum passing threshold includes records that meet the cutoff exactly (`id2`, `id3`), whereas strict `>` drops all `score=5` rows and returns `[]`.
   - **Executable check:** `test_q3_choose_boundary_policy_inclusive_vs_strict` asserts `inclusive=True` returns `['id2', 'id3']` and `inclusive=False` returns `[]`.

## Limitations

- Operates on small in-memory Python mappings rather than Arrow-backed `datasets.Dataset` tables, lazy memory-mapped shards, or streaming iterables.
