# R16-T033 Evidence

- **Branch:** `student/2601010121-r16-t033`
- **Python Version:** `Python 3.14.7`
- **Test Runner:** `python3 -m unittest discover -s chapters/en/chapter1/applied-labs/r16-t033 -p 'test_*.py' -v`

## Genuine Inputs, Expected Results, and Actual Results

| Input Prompt | Budget | Expected Result | Actual Result |
| --- | --- | --- | --- |
| `'one two three four'` | `3` | `retained=['one', 'two', 'three'], removed=1, truncated=True` | `retained=['one', 'two', 'three'], removed=1, truncated=True` (direct & independent match) |
| `'one two three'` | `3` | `retained=['one', 'two', 'three'], removed=0, truncated=False` | `retained=['one', 'two', 'three'], removed=0, truncated=False` (direct & independent match) |
| `''` | `3` | `retained=[], removed=0, truncated=False` | `retained=[], removed=0, truncated=False` (direct & independent match) |
| `'   \t\n  '` | `3` | `retained=[], removed=0, truncated=False` | `retained=[], removed=0, truncated=False` (direct & independent match) |
| `'one two'` | `0` | `retained=[], removed=2, truncated=True` | `retained=[], removed=2, truncated=True` (direct & independent match) |
| `'one two'` | `-1` | `ValueError` | `ValueError` (verified in `test_example.py`) |
| `123`, `budget=True`, `budget=1.5` | `3` / invalid | `TypeError` | `TypeError` (verified in `test_example.py`) |

## Artifacts in `work/R16-T033/`

- `example_output.txt` — CLI comparison run across all fixture cases.
- `test_pass_output.txt` — Full passing `unittest` run (7 tests, exit code 0).
- `test_fail_output.txt` — Deliberate failure verification (`index <= budget` off-by-one bug causing 4 failures, exit code 1) before restoring the fix.
