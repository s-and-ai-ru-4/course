"""Gradient-accumulation optimizer-step accounting and applied scenario assessment."""

from __future__ import annotations


def simulate_optimizer_steps(num_batches: int, accumulation_steps: int) -> list[int]:
    """Return 1-indexed batch numbers where optimizer.step() triggers.

    Triggers every `accumulation_steps` batches and flushes any final partial
    group at `num_batches`. Zero batches produce no optimizer steps.
    """
    if num_batches < 0:
        raise ValueError("num_batches must be non-negative")
    if accumulation_steps <= 0:
        raise ValueError("accumulation_steps must be positive")
    if num_batches == 0:
        return []

    steps: list[int] = []
    for batch_idx in range(1, num_batches + 1):
        if batch_idx % accumulation_steps == 0 or batch_idx == num_batches:
            steps.append(batch_idx)
    return steps


APPLIED_QUESTIONS = [
    {
        "id": "Q1_predict_output",
        "type": "predict_output",
        "prompt": "Given 10 batches and gradient_accumulation_steps=4, after which 1-indexed batches does optimizer.step() run?",
        "answer": [4, 8, 10],
        "rationale": "Batches 4 and 8 complete full 4-batch accumulation windows, and batch 10 flushes the final 2-batch partial group.",
    },
    {
        "id": "Q2_diagnose_failure",
        "type": "diagnose_failure",
        "prompt": "A custom loop runs 10 batches with accumulation=4 but only steps at [4, 8], dropping gradients from batches 9 and 10. What is the bug?",
        "answer": "MISSING_FINAL_PARTIAL_FLUSH",
        "rationale": "The loop checks batch_idx % accumulation_steps == 0 without flushing remaining accumulated gradients at batch_idx == num_batches.",
    },
    {
        "id": "Q3_boundary_policy",
        "type": "boundary_policy",
        "prompt": "When num_batches=0 (empty dataloader), what should the optimizer-step schedule return?",
        "answer": [],
        "rationale": "No forward/backward passes occur on an empty epoch, so zero optimizer steps should be executed.",
    },
]


def verify_applied_questions() -> None:
    """Execute programmatic checks verifying each applied question's factual answer."""
    q1, q2, q3 = APPLIED_QUESTIONS

    # Q1 check: 10 batches, accumulation 4 -> [4, 8, 10]
    actual_q1 = simulate_optimizer_steps(10, 4)
    assert actual_q1 == q1["answer"], f"Q1 mismatch: {actual_q1} != {q1['answer']}"

    # Q2 check: buggy loop without final partial flush yields [4, 8] instead of [4, 8, 10]
    buggy_steps = [b for b in range(1, 11) if b % 4 == 0]
    assert buggy_steps == [4, 8] and buggy_steps != actual_q1
    assert q2["answer"] == "MISSING_FINAL_PARTIAL_FLUSH"

    # Q3 check: 0 batches -> []
    actual_q3 = simulate_optimizer_steps(0, 4)
    assert actual_q3 == q3["answer"] == [], f"Q3 mismatch: {actual_q3}"


if __name__ == "__main__":
    verify_applied_questions()
    print("10 batches, accum 4 ->", simulate_optimizer_steps(10, 4))
    print("0 batches, accum 4 ->", simulate_optimizer_steps(0, 4))
