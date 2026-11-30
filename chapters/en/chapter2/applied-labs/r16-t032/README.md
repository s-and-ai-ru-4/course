# R16-T032: Retrieval with Source Attribution — Boundary-Case Lab

> **Note:** `example.py` is a deterministic **lexical test double** built with the Python standard library only. It is **not** a production vector search or semantic embedding retriever.

## Fixture

```python
DEFAULT_DOCUMENTS = {
    "A": "red apple",
    "B": "green apple",
    "C": "blue sky",
}
```

## Prerequisites

- Python 3 (standard library only; no external packages required)

## Invocation

Run the example script from the repository root:

```bash
python3 chapters/en/chapter2/applied-labs/r16-t032/example.py
```

Run the unit test suite in a fresh process:

```bash
python3 -m unittest discover -s chapters/en/chapter2/applied-labs/r16-t032 -p 'test_*.py'
```

## Expected Output

Running `example.py` with no arguments evaluates `"red apple"` and `"ocean"`:

```text
Lexical Retrieval Test Double (not production vector search)
Fixture: {'A': 'red apple', 'B': 'green apple', 'C': 'blue sky'}
Query: 'red apple' -> [('A', 2), ('B', 1)]
Query: 'ocean' -> []
```

## Boundary Decisions

- **Lowercase word-set normalization (`str.lower().split()`):** Case differences (`"RED APPLE"` vs `"red apple"`) collapse to the same tokens, and duplicate query/document words count once per unique overlapping term.
- **Zero-overlap exclusion:** Documents with `0` overlapping tokens are omitted, so non-matching queries such as `"ocean"` return `[]`.
- **Empty and whitespace-only queries:** `""` and `"   \t\n  "` normalize to an empty word set and return `[]` rather than matching all documents.
- **Deterministic ranking and tie-breaking:** Results are sorted by `(-score, doc_id)` so equal-scoring documents (for example, `"apple"` matching `A` and `B` with score `1`) always order alphabetically by document ID (`A` before `B`), independent of dictionary insertion order.
- **Strict input type checking:** Passing non-`str` values for `query` (such as `None`, `int`, or `list`) or non-mapping / non-`str` values for `documents` raises `TypeError` instead of silently coercing or failing later.

## Limitations

- Whitespace tokenization does not strip punctuation, stem words, or handle subword morphology.
- Set overlap ignores term frequency, word order, and semantic similarity (for example, `"crimson"` will not match `"red"`).
- Designed solely as a reproducible boundary-case test double for attribution and ranking logic, not for production retrieval workloads.
