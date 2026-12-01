"""Deterministic whitespace-token budget preflight with step-by-step state trace.

Note: Whitespace splitting (`str.split()`) is a teaching approximation,
not a model's real subword tokenizer (such as BPE, WordPiece, or SentencePiece).
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class TraceStep:
    step: str
    state: dict[str, object]


@dataclass(frozen=True)
class TracedBudgetResult:
    final: dict[str, object]
    trace: tuple[TraceStep, ...]


def run_budget_trace(prompt: str, budget: int) -> TracedBudgetResult:
    """Execute token-budget preflight and record intermediate state after each step."""
    if not isinstance(prompt, str):
        raise TypeError("prompt must be a str")
    if isinstance(budget, bool) or not isinstance(budget, int):
        raise TypeError("budget must be an int")
    if budget < 0:
        raise ValueError("budget must be non-negative")

    steps: list[TraceStep] = []

    # Step 1: input
    steps.append(TraceStep(step="input", state={"prompt": prompt, "budget": budget}))

    # Step 2: tokens (teaching approximation via whitespace split)
    tokens = prompt.split()
    steps.append(TraceStep(step="tokens", state={"tokens": list(tokens), "total_tokens": len(tokens)}))

    # Step 3: budget
    steps.append(TraceStep(step="budget", state={"budget": budget, "total_tokens": len(tokens)}))

    # Step 4: retained
    retained = tokens[:budget]
    steps.append(TraceStep(step="retained", state={"retained_tokens": list(retained), "retained_count": len(retained)}))

    # Step 5: removed
    removed_count = len(tokens) - len(retained)
    truncated = removed_count > 0
    steps.append(TraceStep(step="removed", state={"removed_count": removed_count, "truncated": truncated}))

    # Step 6: final
    final: dict[str, object] = {
        "prompt": prompt,
        "budget": budget,
        "total_tokens": len(tokens),
        "retained_tokens": retained,
        "removed_count": removed_count,
        "truncated": truncated,
    }
    steps.append(TraceStep(step="final", state=dict(final)))

    return TracedBudgetResult(final=final, trace=tuple(steps))


def verify_trace_invariants(result: TracedBudgetResult) -> None:
    """Assert invariants linking intermediate trace states to the final output."""
    by_step = {entry.step: entry.state for entry in result.trace}
    expected_order = ("input", "tokens", "budget", "retained", "removed", "final")
    if tuple(entry.step for entry in result.trace) != expected_order:
        raise AssertionError(f"Unexpected step sequence: {[e.step for e in result.trace]}")

    tokens = by_step["tokens"]["tokens"]
    budget = by_step["budget"]["budget"]
    retained = by_step["retained"]["retained_tokens"]
    removed_count = by_step["removed"]["removed_count"]
    truncated = by_step["removed"]["truncated"]
    final = result.final

    assert isinstance(tokens, list)
    assert isinstance(budget, int)
    assert isinstance(retained, list)
    assert isinstance(removed_count, int)

    if len(retained) + removed_count != len(tokens):
        raise AssertionError("Token conservation invariant violated: retained + removed != total")
    if len(retained) > budget:
        raise AssertionError("Budget invariant violated: len(retained) > budget")
    if retained != tokens[:budget]:
        raise AssertionError("Prefix invariant violated: retained != tokens[:budget]")
    if final["retained_tokens"] != retained or final["removed_count"] != removed_count:
        raise AssertionError("Final output does not match intermediate trace state")
    if final["truncated"] is not truncated or truncated != (removed_count > 0):
        raise AssertionError("Truncation flag invariant violated")


def main() -> None:
    print("Whitespace-Token Budget State Trace (teaching approximation, not a real model tokenizer)")
    result = run_budget_trace("one two three four", 3)
    verify_trace_invariants(result)
    for entry in result.trace:
        print(f"step={entry.step}: {entry.state}")


if __name__ == "__main__":
    main()
