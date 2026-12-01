# R16-T034 Evidence

- **Branch:** `student/2601010121-r16-t034`
- **Python Version:** `Python 3.14.7`
- **Test Runner:** `python3 -m unittest discover -s chapters/en/chapter4/applied-labs/r16-t034 -p 'test_*.py' -v`

## Genuine Inputs, Expected Results, and Actual Results

| Input Prompt | Budget | Expected Result | Actual Result |
| --- | --- | --- | --- |
| `'one two three four'` | `3` | `retained=['one', 'two', 'three'], removed_count=1, truncated=True`, 6 trace steps | `retained=['one', 'two', 'three'], removed_count=1, truncated=True`, invariants pass |
| `'one two three'` | `3` | `retained=['one', 'two', 'three'], removed_count=0, truncated=False` | `retained=['one', 'two', 'three'], removed_count=0, truncated=False`, invariants pass |
| `''` / `'   \n\t '` | `3` | `retained=[], removed_count=0, truncated=False` | `retained=[], removed_count=0, truncated=False`, invariants pass |
| `'one two'` | `0` | `retained=[], removed_count=2, truncated=True` | `retained=[], removed_count=2, truncated=True`, invariants pass |
| `'one two'` | `-1` | `ValueError` | `ValueError` (verified in `test_example.py`) |
| `None`, `budget=False` | `3` / invalid | `TypeError` | `TypeError` (verified in `test_example.py`) |

## Artifacts in `work/R16-T034/`

- `example_output.txt` — CLI step-by-step trace output (`input`, `tokens`, `budget`, `retained`, `removed`, `final`).
- `test_pass_output.txt` — Full passing `unittest` run (7 tests, exit code 0).
- `test_fail_output.txt` — Deliberate failure verification (`removed_count = 0` bug triggering `AssertionError: Token conservation invariant violated`, 2 failures, exit code 1) before restoring the fix.
