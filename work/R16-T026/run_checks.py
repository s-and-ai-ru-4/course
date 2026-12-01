"""Verification script for R16-T026; exits non-zero on any assertion failure."""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
LAB_DIR = REPO_ROOT / "chapters" / "en" / "chapter6" / "applied-labs" / "r16-t026"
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

    expected_summary = {
        "normalized": "red apple",
        "tokens": [
            {"token": "red", "span": [2, 5], "slice": "red"},
            {"token": "apple", "span": [8, 13], "slice": "apple"},
        ],
        "equivalent": True,
    }
    actual_summary = {
        "normalized": actual_fixture["after_refactored"]["normalized"],
        "tokens": actual_fixture["after_refactored"]["tokens"],
        "equivalent": actual_fixture["equivalent"],
    }
    assert actual_summary == expected_summary, (
        f"Expected {expected_summary!r}, got {actual_summary!r}"
    )

    # 2. Fresh-process unittest discovery
    test_proc = _run(
        [
            sys.executable,
            "-m",
            "unittest",
            "discover",
            "-s",
            "chapters/en/chapter6/applied-labs/r16-t026",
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

    # 3. Fresh-process negative check: deliberate wrong span must exit non-zero
    fail_probe = _run(
        [
            sys.executable,
            "-c",
            (
                "import copy, sys; "
                f"sys.path.insert(0, {str(LAB_DIR)!r}); "
                "from example import DEFAULT_FIXTURE_TEXT, assert_contract_and_equivalence, normalize_with_offsets_baseline; "
                "base = normalize_with_offsets_baseline(DEFAULT_FIXTURE_TEXT); "
                "bad = copy.deepcopy(base); "
                "bad['tokens'][0]['span'] = [1, 4]; "
                "assert_contract_and_equivalence(base, bad)"
            ),
        ]
    )
    assert fail_probe.returncode != 0, (
        "Expected non-zero exit when span result is deliberately wrong"
    )

    report = {
        "task": "R16-T026",
        "tool_versions": {
            "python": python_ver,
            "git": git_ver,
        },
        "inputs": {
            "fixture_text": actual_fixture["fixture_input"],
        },
        "expected": expected_summary,
        "actual": actual_summary,
        "unittest": {
            "command": "python3 -m unittest discover -s chapters/en/chapter6/applied-labs/r16-t026 -p \"test_*.py\"",
            "exit_code": test_proc.returncode,
            "test_count": test_count,
        },
        "negative_failure_probe": {
            "description": "Mutated red span to [1, 4] and ran assert_contract_and_equivalence",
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
        f"All R16-T026 checks passed ({test_count} tests, negative probe exit={fail_probe.returncode})."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
