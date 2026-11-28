import subprocess
import sys
import unittest
from pathlib import Path

from example import SCENARIOS, baseline_decide_action, decide_action


class DecisionExampleTests(unittest.TestCase):

    def test_scenarios_match_expected_decisions(self):
        for scenario in SCENARIOS.values():
            with self.subTest(scenario=scenario):
                actual = decide_action(
                    scenario["size_mb"],
                    scenario["authenticated"],
                )
                self.assertEqual(scenario["expected"], actual)

    def test_refactor_matches_baseline(self):
        for scenario in SCENARIOS.values():
            with self.subTest(scenario=scenario):
                baseline = baseline_decide_action(
                    scenario["size_mb"],
                    scenario["authenticated"],
                )
                actual = decide_action(
                    scenario["size_mb"],
                    scenario["authenticated"],
                )
                self.assertEqual(baseline, actual)

    def test_each_scenario_runs_in_a_fresh_process(self):
        script = Path(__file__).with_name("example.py")

        for name, scenario in SCENARIOS.items():
            with self.subTest(scenario=name):
                result = subprocess.run(
                    [sys.executable, str(script), name],
                    capture_output=True,
                    text=True,
                    check=False,
                )

                self.assertEqual(result.returncode, 0)
                self.assertIn(
                    f"Expected: {scenario['expected']}",
                    result.stdout,
                )
                self.assertIn("Equivalent: True", result.stdout)

    def test_invalid_scenario_fails(self):
        script = Path(__file__).with_name("example.py")

        result = subprocess.run(
            [sys.executable, str(script), "unknown"],
            capture_output=True,
            text=True,
            check=False,
        )

        self.assertNotEqual(result.returncode, 0)


if __name__ == "__main__":
    unittest.main()
