import sys


# Original baseline: all decisions in one function.
def baseline_decide_action(size_mb, authenticated):
    if size_mb is None or authenticated is None:
        return "NEED_INFORMATION"

    if not authenticated:
        return "NEED_AUTHENTICATION"

    if size_mb < 0:
        return "INVALID_SIZE"

    if size_mb > 5000:
        return "USE_GIT_LFS"

    return "UPLOAD_FILE"


# Refactoring: extract the size-related responsibility.
def decide_size(size_mb):
    if size_mb < 0:
        return "INVALID_SIZE"

    if size_mb > 5000:
        return "USE_GIT_LFS"

    return "UPLOAD_FILE"


# Refactored decision function.
def decide_action(size_mb, authenticated):
    if size_mb is None or authenticated is None:
        return "NEED_INFORMATION"

    if not authenticated:
        return "NEED_AUTHENTICATION"

    return decide_size(size_mb)


# Three required teaching scenarios.
SCENARIOS = {
    "normal": {
        "size_mb": 100,
        "authenticated": True,
        "expected": "UPLOAD_FILE",
    },
    "boundary": {
        "size_mb": 5000,
        "authenticated": True,
        "expected": "UPLOAD_FILE",
    },
    "missing": {
        "size_mb": None,
        "authenticated": True,
        "expected": "NEED_INFORMATION",
    },
}


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in SCENARIOS:
        print("Usage: python3 example.py normal|boundary|missing")
        sys.exit(1)

    scenario = SCENARIOS[sys.argv[1]]

    baseline = baseline_decide_action(
        scenario["size_mb"],
        scenario["authenticated"],
    )

    actual = decide_action(
        scenario["size_mb"],
        scenario["authenticated"],
    )

    print(f"Scenario: {sys.argv[1]}")
    print(f"Expected: {scenario['expected']}")
    print(f"Baseline: {baseline}")
    print(f"Actual:   {actual}")
    print(f"Equivalent: {baseline == actual}")
