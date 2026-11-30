"""A deterministic whitespace-token budget teaching approximation."""
from dataclasses import dataclass

@dataclass(frozen=True)
class BudgetResult:
    retained: list[str]
    removed_count: int
    truncated: bool


def preflight(text: str, budget: int) -> BudgetResult:
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    if budget < 0:
        raise ValueError("budget must be non-negative")
    tokens = text.split()
    retained = tokens[:budget]
    removed = len(tokens) - len(retained)
    return BudgetResult(retained, removed, removed > 0)

if __name__ == "__main__":
    print(preflight("one two three four", 3))
