# R16-T029 Evidence

- **Branch:** `student/2601010121-r16-t029`
- **Python Version:** `Python 3.14.7`
- **Test Runner:** `python3 -m unittest discover -s chapters/en/chapter5/applied-labs/r16-t029 -p 'test_*.py' -v`

## Genuine Inputs, Expected Results, and Actual Results

Inclusive rectangular geofence: `latitude in [10, 20]`, `longitude in [70, 80]`, coordinate order `(latitude, longitude)`.

| Input / Configuration | Expected Result | Actual Result |
| --- | --- | --- |
| `(15, 75)` | `inside=True` | `inside=True` |
| `(10, 70)` (boundary) | `inside=True` | `inside=True` |
| `(20, 80)` (boundary) | `inside=True` | `inside=True` |
| `(21, 75)` (outside) | `inside=False` | `inside=False` |
| `(100, 75)` (invalid latitude) | `ValueError` | `ValueError` (verified in `test_example.py`) |
| `(15, 181)`, `(nan, 75)` | `ValueError` | `ValueError` (verified in `test_example.py`) |
| `('15', 75)`, `(True, 75)` | `TypeError` | `TypeError` (verified in `test_example.py`) |
| Controlled batches `(10, 100, 1000)` | `10/10`, `100/100`, `1000/1000` correct | `10/10` (`0.0039 ms`), `100/100` (`0.0202 ms`), `1000/1000` (`0.1950 ms`) |

## Artifacts in `work/R16-T029/`

- `example_output.txt` — CLI run with boundary points and 3 controlled batch sizes.
- `test_pass_output.txt` — Full passing `unittest` run (7 tests, exit code 0).
- `test_fail_output.txt` — Deliberate failure verification (strict `<` instead of `<=` excluding boundary points, causing 2 failures, exit code 1) before restoring the fix.
