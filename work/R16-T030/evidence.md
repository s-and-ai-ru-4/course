# R16-T030 Evidence

- **Branch:** `student/2601010121-r16-t030`
- **Python Version:** `Python 3.14.7`
- **Test Runner:** `python3 -m unittest discover -s chapters/en/chapter5/applied-labs/r16-t030 -p 'test_*.py' -v`

## Genuine Inputs, Expected Results, and Actual Results

Fixture: `[{'id': 'id1', 'score': 2}, {'id': 'id2', 'score': 5}, {'id': 'id3', 'score': 5}]`

| Case / Question | Expected Result | Actual Result |
| --- | --- | --- |
| Q1: `score >= 5`, project `'id'` | `['id2', 'id3']` | `['id2', 'id3']` |
| Q2: Source immutability after call | `records == copy.deepcopy(records)` | `records == copy.deepcopy(records)` |
| Q3: Boundary policy (`>= 5` vs `> 5`) | `['id2', 'id3']` vs `[]` | `['id2', 'id3']` vs `[]` |
| Empty input `[]` | `[]` | `[]` |
| Missing `'score'` or `'id'` key | `KeyError` | `KeyError` (verified in `test_example.py`) |
| Invalid types (`min_score=True`, `score='5'`) | `TypeError` | `TypeError` (verified in `test_example.py`) |

## Artifacts in `work/R16-T030/`

- `example_output.txt` — CLI run showing inclusive filtering and strict boundary check.
- `test_pass_output.txt` — Full passing `unittest` run (6 tests, exit code 0).
- `test_fail_output.txt` — Deliberate failure verification (using strict `>` instead of `>=` when `inclusive=True`, causing 2 failures, exit code 1) before restoring the fix.
