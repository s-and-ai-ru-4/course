
import json
import platform
import sys
from pathlib import Path

# Repository ka main folder find karo
REPO_ROOT = Path(__file__).resolve().parents[2]

# Lab folder ka path
LAB_DIR = REPO_ROOT / "chapters/en/chapter1/applied-labs/r16-t023"
sys.path.insert(0, str(LAB_DIR))

from example import apply_budget

# Expected results (fixture table)
fixtures = [
    {
        "input": "one two three four",
        "budget": 3,
        "expected": {
            "original_tokens": 4,
            "budget": 3,
            "retained_tokens": ["one", "two", "three"],
            "removed_tokens": 1,
            "truncated": True
        }
    },
    {
        "input": "",
        "budget": 3,
        "expected": {
            "original_tokens": 0,
            "budget": 3,
            "retained_tokens": [],
            "removed_tokens": 0,
            "truncated": False
        }
    },
    {
        "input": "alpha beta",
        "budget": 0,
        "expected": {
            "original_tokens": 2,
            "budget": 0,
            "retained_tokens": [],
            "removed_tokens": 2,
            "truncated": True
        }
    }
]

records = []

for case in fixtures:
    actual = apply_budget(case["input"], case["budget"])

    assert actual == case["expected"], (
        f"Mismatch for input: {case['input']}"
    )

    records.append({
        "input": case["input"],
        "budget": case["budget"],
        "expected": case["expected"],
        "actual": actual,
        "passed": True
    })

# Python aur system information
report = {
    "python_version": sys.version,
    "platform": platform.platform(),
    "results": records
}

# Results ko JSON file mein save karo
output_file = Path(__file__).with_name("results.json")
output_file.write_text(json.dumps(report, indent=2) + "\n")

print("All expected-vs-actual checks passed!")
print(f"Evidence saved to: {output_file}")
