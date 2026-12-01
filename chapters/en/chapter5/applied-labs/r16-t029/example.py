"""Inclusive rectangular teaching geofence and controlled evaluation experiment.

Coordinate order is (latitude, longitude).
Note: This rectangular bounding-box fixture is NOT a spherical-distance,
Haversine, or geodesic model.
"""

from __future__ import annotations

import math
import time
from dataclasses import dataclass

LAT_MIN = 10.0
LAT_MAX = 20.0
LON_MIN = 70.0
LON_MAX = 80.0


@dataclass(frozen=True)
class EvaluationSummary:
    batch_size: int
    records_processed: int
    inside_count: int
    outside_count: int
    correct_classifications: int
    elapsed_ms: float


def validate_coordinate(lat: float, lon: float) -> tuple[float, float]:
    """Validate coordinate order (latitude, longitude) within Earth bounds."""
    if isinstance(lat, bool) or not isinstance(lat, (int, float)):
        raise TypeError("latitude must be a real number")
    if isinstance(lon, bool) or not isinstance(lon, (int, float)):
        raise TypeError("longitude must be a real number")
    lat_f = float(lat)
    lon_f = float(lon)
    if not (math.isfinite(lat_f) and math.isfinite(lon_f)):
        raise ValueError("coordinates must be finite numbers")
    if not (-90.0 <= lat_f <= 90.0):
        raise ValueError(f"invalid latitude {lat}: must be within [-90, 90]")
    if not (-180.0 <= lon_f <= 180.0):
        raise ValueError(f"invalid longitude {lon}: must be within [-180, 180]")
    return lat_f, lon_f


def is_inside_geofence(lat: float, lon: float) -> bool:
    """Return True iff (latitude, longitude) lies inside inclusive [10,20] x [70,80]."""
    lat_f, lon_f = validate_coordinate(lat, lon)
    return (LAT_MIN <= lat_f <= LAT_MAX) and (LON_MIN <= lon_f <= LON_MAX)


def build_labeled_batch(size: int) -> list[tuple[float, float, bool]]:
    """Generate a deterministic synthetic batch of (lat, lon, expected_inside) records."""
    if size <= 0:
        raise ValueError("size must be positive")
    seed_cases: list[tuple[float, float, bool]] = [
        (15.0, 75.0, True),   # interior
        (10.0, 70.0, True),   # lower-left boundary
        (20.0, 80.0, True),   # upper-right boundary
        (21.0, 75.0, False),  # outside north
        (15.0, 69.5, False),  # outside west
    ]
    return [seed_cases[i % len(seed_cases)] for i in range(size)]


def evaluate_batch(size: int) -> EvaluationSummary:
    """Evaluate classification correctness and elapsed time on a controlled batch."""
    records = build_labeled_batch(size)
    inside_count = 0
    outside_count = 0
    correct = 0

    start = time.perf_counter()
    for lat, lon, expected in records:
        predicted = is_inside_geofence(lat, lon)
        if predicted:
            inside_count += 1
        else:
            outside_count += 1
        if predicted is expected:
            correct += 1
    elapsed_ms = (time.perf_counter() - start) * 1000.0

    return EvaluationSummary(
        batch_size=size,
        records_processed=len(records),
        inside_count=inside_count,
        outside_count=outside_count,
        correct_classifications=correct,
        elapsed_ms=elapsed_ms,
    )


def run_controlled_comparison(sizes: tuple[int, ...] = (10, 100, 1000)) -> list[EvaluationSummary]:
    """Compare three controlled batch sizes on correctness and runtime."""
    return [evaluate_batch(size) for size in sizes]


def main() -> None:
    print("Inclusive Rectangular Teaching Geofence: lat=[10, 20], lon=[70, 80]")
    print("Note: NOT a spherical-distance or geodesic model.")
    for point in [(15, 75), (10, 70), (21, 75)]:
        print(f"Point {point} -> inside={is_inside_geofence(*point)}")
    print("Controlled batch comparison:")
    for summary in run_controlled_comparison():
        print(
            f"  size={summary.batch_size}: processed={summary.records_processed}, "
            f"inside={summary.inside_count}, outside={summary.outside_count}, "
            f"correct={summary.correct_classifications}/{summary.records_processed}, "
            f"elapsed_ms={summary.elapsed_ms:.4f}"
        )


if __name__ == "__main__":
    main()
