"""R16-T039: Local worked decision example.

This is a deterministic teaching fixture, not a real ML model.
"""


def decide(facts):
    """Apply a small, explicit decision rule to input facts."""
    if facts.get("confidence") is None:
        return "NEED_INFORMATION"

    if facts["confidence"] >= facts["threshold"]:
        return "PROCESS"

    return "REJECT"


def check_decision_table(scenarios):
    """Return mismatches between expected and actual decisions."""
    errors = []

    for scenario in scenarios:
        actual = decide(scenario["facts"])
        expected = scenario["expected"]

        if actual != expected:
            errors.append(
                f"{scenario['name']}: expected {expected}, got {actual}"
            )

    return errors


def run_experiment():
    scenarios = [
        {
            "name": "normal",
            "facts": {"confidence": 0.85, "threshold": 0.70},
            "expected": "PROCESS",
            "rationale": "The confidence value is above the threshold.",
        },
        {
            "name": "boundary",
            "facts": {"confidence": 0.70, "threshold": 0.70},
            "expected": "PROCESS",
            "rationale": "The rule includes values equal to the threshold.",
        },
        {
            "name": "missing",
            "facts": {"confidence": None, "threshold": 0.70},
            "expected": "NEED_INFORMATION",
            "rationale": "A missing confidence value cannot be evaluated.",
        },
    ]

    print("R16-T039: Local decision-table experiment")
    print("Teaching fixture only; no model is loaded.")
    print()

    correct = 0

    for scenario in scenarios:
        actual = decide(scenario["facts"])
        expected = scenario["expected"]
        passed = actual == expected

        if passed:
            correct += 1

        print(f"Scenario: {scenario['name']}")
        print(f"Input facts: {scenario['facts']}")
        print(f"Expected: {expected}")
        print(f"Actual: {actual}")
        print(f"Rationale: {scenario['rationale']}")
        print(f"Correct: {passed}")
        print()

    print(f"Correct decisions: {correct}/{len(scenarios)}")
    print(f"Decision correctness: {correct / len(scenarios):.2f}")

    errors = check_decision_table(scenarios)
    print(f"Decision-table check: {'PASS' if not errors else 'FAIL'}")

    # Compare three controlled fixture sizes.
    print()
    print("Fixture-size comparison:")
    for size in (1, 2, 3):
        subset = scenarios[:size]
        matched = sum(
            decide(item["facts"]) == item["expected"]
            for item in subset
        )
        print(
            f"Size: {size} | "
            f"Correct: {matched}/{size} | "
            f"Correctness: {matched / size:.2f}"
        )


if __name__ == "__main__":
    run_experiment()
