"""Deterministic dataset filtering and column projection (teaching simulation).

Preserves record IDs, original order, and source immutability using
Python standard library data structures only (not `datasets.Dataset`).
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import Any

DEFAULT_RECORDS: tuple[dict[str, Any], ...] = (
    {"id": "id1", "score": 2},
    {"id": "id2", "score": 5},
    {"id": "id3", "score": 5},
)


def filter_and_project(
    records: Sequence[Mapping[str, Any]],
    *,
    min_score: int | float = 5,
    column: str = "id",
    inclusive: bool = True,
) -> list[Any]:
    """Filter records by score threshold and project `column` without mutating inputs."""
    if isinstance(min_score, bool) or not isinstance(min_score, (int, float)):
        raise TypeError("min_score must be a real number")
    if not isinstance(column, str) or not column:
        raise TypeError("column must be a non-empty str")

    projected: list[Any] = []
    for index, record in enumerate(records):
        if not isinstance(record, Mapping):
            raise TypeError(f"record at index {index} must be a mapping")
        if "score" not in record:
            raise KeyError(f"record at index {index} is missing 'score'")
        if column not in record:
            raise KeyError(f"record at index {index} is missing '{column}'")

        score = record["score"]
        if isinstance(score, bool) or not isinstance(score, (int, float)):
            raise TypeError(f"record at index {index} has non-numeric score")

        passes = score >= min_score if inclusive else score > min_score
        if passes:
            projected.append(record[column])

    return projected


def main() -> None:
    records = [dict(row) for row in DEFAULT_RECORDS]
    print("Dataset Filtering and Column Projection (standard-library simulation)")
    print(f"Source records: {records}")
    result = filter_and_project(records, min_score=5, column="id", inclusive=True)
    print(f"Filtered (score >= 5) & projected ('id'): {result}")
    strict_result = filter_and_project(records, min_score=5, column="id", inclusive=False)
    print(f"Boundary check (strict score > 5): {strict_result}")


if __name__ == "__main__":
    main()
