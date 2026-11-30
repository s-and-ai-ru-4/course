# R16-T032 Evidence

- **Branch:** `student/2601010121-r16-t032`
- **Python Version:** `Python 3.14.7`
- **Test Runner:** `python3 -m unittest discover -s chapters/en/chapter2/applied-labs/r16-t032 -p 'test_*.py' -v`

## Genuine Inputs, Expected Results, and Actual Results

Fixture: `{"A": "red apple", "B": "green apple", "C": "blue sky"}`

| Input Query | Expected Result | Actual Result |
| --- | --- | --- |
| `'red apple'` | `[('A', 2), ('B', 1)]` | `[('A', 2), ('B', 1)]` |
| `'ocean'` | `[]` | `[]` |
| `'apple'` (single-word & tie-break) | `[('A', 1), ('B', 1)]` | `[('A', 1), ('B', 1)]` |
| `'RED APPLE'` (uppercase) | `[('A', 2), ('B', 1)]` | `[('A', 2), ('B', 1)]` |
| `''` (empty) | `[]` | `[]` |
| `'   '` (whitespace-only) | `[]` | `[]` |
| `None`, `123`, `['red', 'apple']` | `TypeError` | `TypeError` (verified in `test_example.py`) |

## Artifacts in `work/R16-T032/`

- `example_output.txt` — CLI run across boundary queries.
- `test_pass_output.txt` — Full passing `unittest` run (12 tests, exit code 0).
- `test_fail_output.txt` — Deliberate failure verification (ascending sort bug causing 3 failures, exit code 1) before restoring the fix.
