"""Three-scenario worked decision example with intermediate state trace for Chapter 5 Introduction."""

from __future__ import annotations


def evaluate_dataset_strategy(facts: dict) -> tuple[str, list[dict]]:
    """Evaluate dataset loading strategy and record intermediate state after each step."""
    trace: list[dict] = []

    # Step 1: Check required input facts
    has_size = isinstance(facts.get("dataset_gb"), (int, float)) and facts["dataset_gb"] > 0
    has_ram = isinstance(facts.get("ram_gb"), (int, float)) and facts["ram_gb"] > 0
    has_hub_id = isinstance(facts.get("hub_id"), str) and bool(facts["hub_id"].strip())
    trace.append({
        "step": "validate_inputs",
        "complete": has_size and has_ram and has_hub_id,
    })

    if not (has_size and has_ram and has_hub_id):
        decision = "REQUEST_MISSING_FACTS"
        trace.append({"step": "final_decision", "decision": decision})
        return decision, trace

    # Step 2: Compute memory pressure ratio (dataset size vs available RAM)
    ratio = facts["dataset_gb"] / facts["ram_gb"]
    fits_comfortably = ratio <= 0.5
    trace.append({
        "step": "memory_check",
        "ratio": round(ratio, 3),
        "fits_comfortably": fits_comfortably,
    })

    # Step 3: Decide between standard load_dataset and streaming=True
    decision = "STANDARD_LOAD_DATASET" if fits_comfortably else "ENABLE_STREAMING"
    trace.append({"step": "final_decision", "decision": decision})
    return decision, trace


def check_decision_table(scenarios: list[dict]) -> None:
    """Verify every scenario matches its expected decision and state-trace invariant."""
    for item in scenarios:
        actual, trace = evaluate_dataset_strategy(item["facts"])
        # Invariant: final trace entry must match the returned decision
        assert trace[-1]["decision"] == actual, "State trace invariant violated"
        if not trace[0]["complete"]:
            assert actual == "REQUEST_MISSING_FACTS", "Incomplete facts invariant violated"
        else:
            expected_from_state = "STANDARD_LOAD_DATASET" if trace[1]["fits_comfortably"] else "ENABLE_STREAMING"
            assert actual == expected_from_state, "Memory-state invariant violated"
        if actual != item["expected_decision"]:
            raise AssertionError(
                f"{item['name']}: expected {item['expected_decision']}, got {actual}"
            )


SCENARIOS = [
    {
        "name": "normal_small_dataset",
        "facts": {"hub_id": "squad", "dataset_gb": 0.1, "ram_gb": 16.0},
        "expected_decision": "STANDARD_LOAD_DATASET",
        "rationale": "Small Hub dataset fits well within local RAM, so default load_dataset() with Arrow caching is ideal.",
    },
    {
        "name": "boundary_half_ram_limit",
        "facts": {"hub_id": "c4-subset", "dataset_gb": 8.0, "ram_gb": 16.0},
        "expected_decision": "STANDARD_LOAD_DATASET",
        "rationale": "At the exact 0.5 RAM ratio boundary, local Arrow memory-mapping still succeeds without streaming.",
    },
    {
        "name": "missing_ram_information",
        "facts": {"hub_id": "openwebtext", "dataset_gb": 40.0},
        "expected_decision": "REQUEST_MISSING_FACTS",
        "rationale": "Without available RAM, we cannot verify whether local caching will exhaust memory.",
    },
]


if __name__ == "__main__":
    check_decision_table(SCENARIOS)
    for sc in SCENARIOS:
        dec, st = evaluate_dataset_strategy(sc["facts"])
        print(f"{sc['name']} -> {dec} | trace={st}")
