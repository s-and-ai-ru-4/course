"""Three-scenario worked decision example with an offline service adapter for Chapter 8 Introduction."""

from __future__ import annotations
from typing import Callable


def local_issue_lookup_adapter(error_signature: str) -> dict:
    """Deterministic offline adapter simulating an issue-tracker / Hub search service.

    Does NOT establish live network availability, rate limits, authentication,
    or up-to-date community thread rankings on the real Hugging Face Hub/GitHub.
    """
    fixtures = {
        "CUDA_OOM_BATCH_64": {"known_issue": True, "solution": "REDUCE_BATCH_SIZE"},
        "DEPRECATION_WARN_V4": {"known_issue": True, "solution": "UPGRADE_API_CALL"},
    }
    return fixtures.get(error_signature, {"known_issue": False, "solution": None})


def decide_debugging_action(
    facts: dict,
    lookup_service: Callable[[str], dict] = local_issue_lookup_adapter,
) -> str:
    """Decide next debugging action from input facts and a callable lookup adapter."""
    repro = facts.get("minimal_repro")
    err_sig = facts.get("error_signature")

    if not err_sig or repro is None:
        return "GATHER_MINIMAL_REPRO"

    result = lookup_service(err_sig)
    if result.get("known_issue") and result.get("solution"):
        return result["solution"]

    if repro is True:
        return "OPEN_FORUM_ISSUE"
    return "GATHER_MINIMAL_REPRO"


def check_decision_table(
    scenarios: list[dict],
    lookup_service: Callable[[str], dict] = local_issue_lookup_adapter,
) -> None:
    """Verify each scenario's expected decision; raise AssertionError if tampered."""
    for item in scenarios:
        actual = decide_debugging_action(item["facts"], lookup_service=lookup_service)
        if actual != item["expected_decision"]:
            raise AssertionError(
                f"{item['name']}: expected {item['expected_decision']}, got {actual}"
            )


SCENARIOS = [
    {
        "name": "normal_known_error_with_repro",
        "facts": {"error_signature": "CUDA_OOM_BATCH_64", "minimal_repro": True},
        "expected_decision": "REDUCE_BATCH_SIZE",
        "rationale": "Searching the error message immediately surfaces a known fix before opening a new thread.",
    },
    {
        "name": "boundary_novel_error_with_minimal_repro",
        "facts": {"error_signature": "CUSTOM_TOKENIZER_SEGFAULT", "minimal_repro": True},
        "expected_decision": "OPEN_FORUM_ISSUE",
        "rationale": "When no existing issue matches and a minimal self-contained repro exists, posting a new forum question is appropriate.",
    },
    {
        "name": "missing_repro_information",
        "facts": {"error_signature": "CUDA_OOM_BATCH_64"},
        "expected_decision": "GATHER_MINIMAL_REPRO",
        "rationale": "Even for a suspected error, missing reproduction context requires isolating a minimal script first.",
    },
]


if __name__ == "__main__":
    check_decision_table(SCENARIOS)
    for sc in SCENARIOS:
        dec = decide_debugging_action(sc["facts"])
        print(f"{sc['name']} -> {dec}")
