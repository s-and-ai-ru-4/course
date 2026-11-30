"""Split timestamped observations chronologically without future leakage."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Split:
    train: list[tuple[int, str]]
    validation: list[tuple[int, str]]
    test: list[tuple[int, str]]


def chronological_split(observations: list[tuple[int, str]]) -> Split:
    timestamps = [timestamp for timestamp, _ in observations]
    if len(timestamps) != len(set(timestamps)):
        raise ValueError("timestamps must be unique")
    ordered = sorted(observations, key=lambda item: item[0])
    n = len(ordered)
    train_end = int(n * 0.6)
    validation_end = train_end + int(n * 0.2)
    return Split(ordered[:train_end], ordered[train_end:validation_end], ordered[validation_end:])

if __name__ == "__main__":
    sample = [(i, f"obs-{i}") for i in range(10)]
    result = chronological_split(sample)
    print(f"train={len(result.train)}, validation={len(result.validation)}, test={len(result.test)}")
