# R16-T042: Streaming JSONL Category Aggregation

- **Lesson connection & limit:** Demonstrates single-pass streaming aggregation with bounded category memory on a local JSONL file. Does not simulate HTTP streaming or Arrow caching.
- **Boundary decisions:** `{"category": "A"}` -> `{"A": 1}`; empty input (`0` lines) -> `{}`; malformed JSON or missing `category` -> raises `ValueError` with the 1-based line number.
- **Run tests:** `python3 -m unittest discover -s chapters/en/chapter5/applied-labs/r16-t042 -p "test_*.py"`
