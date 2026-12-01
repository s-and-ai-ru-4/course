"""Deterministic local whitespace-token budget preflight (teaching approximation).

Note: Whitespace splitting (`str.split()`) is a teaching approximation,
not a real model tokenizer (such as BPE, WordPiece, or SentencePiece).
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class PreflightResult:
    prompt: str
    budget: int
    total_tokens: int
    retained_tokens: list[str]
    removed_count: int
    truncated: bool


def _validate_inputs(prompt: str, budget: int) -> None:
    if not isinstance(prompt, str):
        raise TypeError("prompt must be a str")
    if isinstance(budget, bool) or not isinstance(budget, int):
        raise TypeError("budget must be an int")
    if budget < 0:
        raise ValueError("budget must be non-negative")


def preflight_token_budget(prompt: str, budget: int) -> PreflightResult:
    """Direct preflight implementation that iterates and partitions tokens."""
    _validate_inputs(prompt, budget)
    tokens = prompt.split()
    retained: list[str] = []
    removed_count = 0
    for index, token in enumerate(tokens):
        if index < budget:
            retained.append(token)
        else:
            removed_count += 1
    return PreflightResult(
        prompt=prompt,
        budget=budget,
        total_tokens=len(tokens),
        retained_tokens=retained,
        removed_count=removed_count,
        truncated=removed_count > 0,
    )


def independent_budget_calculation(prompt: str, budget: int) -> PreflightResult:
    """Simpler independent slice-and-count calculation on the same contract."""
    _validate_inputs(prompt, budget)
    tokens = prompt.split()
    retained = tokens[:budget]
    removed_count = max(0, len(tokens) - budget)
    return PreflightResult(
        prompt=prompt,
        budget=budget,
        total_tokens=len(tokens),
        retained_tokens=retained,
        removed_count=removed_count,
        truncated=len(tokens) > budget,
    )


EXPECTED_CASES: list[tuple[str, int, list[str], int, bool]] = [
    ("one two three four", 3, ["one", "two", "three"], 1, True),
    ("one two three", 3, ["one", "two", "three"], 0, False),
    ("", 3, [], 0, False),
    ("   \t\n  ", 3, [], 0, False),
    ("one two", 0, [], 2, True),
]


def compare_approaches() -> list[tuple[str, int, PreflightResult, PreflightResult, bool]]:
    """Compare direct implementation, independent calculation, and expected table."""
    comparisons = []
    for prompt, budget, exp_retained, exp_removed, exp_truncated in EXPECTED_CASES:
        direct = preflight_token_budget(prompt, budget)
        independent = independent_budget_calculation(prompt, budget)
        matches_all = (
            direct == independent
            and direct.retained_tokens == exp_retained
            and direct.removed_count == exp_removed
            and direct.truncated is exp_truncated
        )
        comparisons.append((prompt, budget, direct, independent, matches_all))
    return comparisons


def main() -> None:
    print("Whitespace-Token Budget Preflight (teaching approximation, not a real model tokenizer)")
    for prompt, budget, direct, independent, matches in compare_approaches():
        status = "MATCH" if matches else "MISMATCH"
        print(
            f"[{status}] prompt={prompt!r} budget={budget} -> "
            f"direct=(retained={direct.retained_tokens}, removed={direct.removed_count}, truncated={direct.truncated}) | "
            f"independent=(retained={independent.retained_tokens}, removed={independent.removed_count}, truncated={independent.truncated})"
        )


if __name__ == "__main__":
    main()
