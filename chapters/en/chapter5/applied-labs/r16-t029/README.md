# R16-T029: Geofence Membership — Evaluation Experiment

> **Note:** This lab implements an **inclusive rectangular teaching geofence** (`latitude in [10, 20]`, `longitude in [70, 80]`, coordinate order `(latitude, longitude)`). It is **not** a spherical-distance, Haversine, or geodesic model, and makes no claim about real-world model accuracy or hardware performance.

## Prerequisites

- Python 3 (standard library only; no external packages, model downloads, or GPUs required)

## Invocation

Run the evaluation script from the repository root:

```bash
python3 chapters/en/chapter5/applied-labs/r16-t029/example.py
```

Run the unit test suite in a fresh process:

```bash
python3 -m unittest discover -s chapters/en/chapter5/applied-labs/r16-t029 -p 'test_*.py'
```

## Expected Output

```text
Inclusive Rectangular Teaching Geofence: lat=[10, 20], lon=[70, 80]
Note: NOT a spherical-distance or geodesic model.
Point (15, 75) -> inside=True
Point (10, 70) -> inside=True
Point (21, 75) -> inside=False
Controlled batch comparison:
  size=10: processed=10, inside=6, outside=4, correct=10/10, elapsed_ms=<measured>
  size=100: processed=100, inside=60, outside=40, correct=100/100, elapsed_ms=<measured>
  size=1000: processed=1000, inside=600, outside=400, correct=1000/1000, elapsed_ms=<measured>
```

## Evaluation Focus and Observed Trade-Off

- **Three controlled batch sizes (`10`, `100`, `1000`):** Measures `records_processed`, `correct_classifications`, and wall-clock `elapsed_ms` via `time.perf_counter()`.
- **Correctness & trade-off:** All three configurations achieve `100%` classification correctness against the inclusive rectangular rule, while total processing time grows linearly with batch size (`O(N)` per-record bounds checks).

## Limitations

- Rectangular degree bounds distort true surface distances away from the equator and do not account for Earth curvature, dateline wrapping, or GPS sensor noise.
