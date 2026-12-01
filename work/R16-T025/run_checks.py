"""Verification script for R16-T025; exits non-zero on any assertion failure."""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
LAB_DIR = REPO_ROOT / "chapters" / "en" / "chapter9" / "applied-labs" / "r16-t025"
OUT_DIR = Path(__file__).resolve().parent


def _run(cmd: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        cmd,
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=False,
    )


def main() -> int:
    python_ver = _run([sys.executable, "--version"]).stdout.strip()
    git_ver = _run(["git", "--version"]).stdout.strip()

    # 1. Fresh-process execution of example.py
    example_proc = _run([sys.executable, str(LAB_DIR / "example.py")])
    assert example_proc.returncode == 0, f"example.py failed: {example_proc.stderr}"
    actual_fixture = json.loads(example_proc.stdout)

    expected_decisions = {
        "normal": "LOAD_VIA_INFERENCE_API",
        "boundary": "REJECT_UNSUPPORTED_OVERRIDE",
        "missing_information": "REJECT_MISSING_METADATA",
    }
    actual_decisions = {
        row["scenario"]: row["actual_decision"] for row in actual_fixture["scenarios"]
    }
    assert actual_decisions == expected_decisions, (
        f"Expected decisions {expected_decisions!r}, got {actual_decisions!r}"
    )

    # 2. Fresh-process unittest discovery
    test_proc = _run(
        [
            sys.executable,
            "-m",
            "unittest",
            "discover",
            "-s",
            "chapters/en/chapter9/applied-labs/r16-t025",
            "-p",
            "test_*.py",
            "-v",
        ]
    )
    assert test_proc.returncode == 0, f"unittest failed:\n{test_proc.stderr}"
    match = re.search(r"Ran (\d+) tests?", test_proc.stderr)
    assert match is not None, f"Could not parse test count from:\n{test_proc.stderr}"
    test_count = int(match.group(1))
    assert test_count > 0, f"Expected nonzero test count, got {test_count}"

    # 3. Fresh-process negative check: deliberate decision change must exit non-zero
    fail_probe = _run(
        [
            sys.executable,
            "-c",
            (
                "import copy, sys; "
                f"sys.path.insert(0, {str(LAB_DIR)!r}); "
                "from example import PUBLISHED_DECISION_TABLE, check_decision_table; "
                "bad = copy.deepcopy(list(PUBLISHED_DECISION_TABLE)); "
                "bad[0]['decision'] = 'REJECT_MISSING_METADATA'; "
                "check_decision_table(bad)"
            ),
        ]
    )
    assert fail_probe.returncode != 0, (
        "Expected non-zero exit when decision table is deliberately changed"
    )

    report = {
        "task": "R16-T025",
        "tool_versions": {
            "python": python_ver,
            "git": git_ver,
        },
        "inputs": [
            {
                "scenario": row["scenario"],
                "input_facts": row["input_facts"],
            }
            for row in actual_fixture["scenarios"]
        ],
        "expected": expected_decisions,
        "actual": actual_decisions,
        "unittest": {
            "command": "python3 -m unittest discover -s chapters/en/chapter9/applied-labs/r16-t025 -p \"test_*.py\"",
            "exit_code": test_proc.returncode,
            "test_count": test_count,
        },
        "negative_failure_probe": {
            "description": "Mutated normal scenario expected decision to REJECT_MISSING_METADATA",
            "exit_code": fail_probe.returncode,
            "nonzero_exit_verified": fail_probe.returncode != 0,
        },
        "example_output": actual_fixture,
    }

    (OUT_DIR / "check-results.json").write_text(
        json.dumps(report, indent=2) + "\n", encoding="utf-8"
    )
    (OUT_DIR / "unittest-output.txt").write_text(
        test_proc.stderr, encoding="utf-8"
    )
    print(
        f"All R16-T025 checks passed ({test_count} tests, negative probe exit={fail_probe.returncode})."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
