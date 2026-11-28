import unittest

from example import decide, check_decision_table


class TestDecisionExample(unittest.TestCase):
    def test_normal_scenario(self):
        facts = {"confidence": 0.85, "threshold": 0.70}
        self.assertEqual(decide(facts), "PROCESS")

    def test_boundary_scenario(self):
        facts = {"confidence": 0.70, "threshold": 0.70}
        self.assertEqual(decide(facts), "PROCESS")

    def test_missing_information(self):
        facts = {"confidence": None, "threshold": 0.70}
        self.assertEqual(decide(facts), "NEED_INFORMATION")

    def test_below_threshold(self):
        facts = {"confidence": 0.40, "threshold": 0.70}
        self.assertEqual(decide(facts), "REJECT")

    def test_decision_table_passes(self):
        scenarios = [
            {
                "name": "normal",
                "facts": {"confidence": 0.85, "threshold": 0.70},
                "expected": "PROCESS",
            },
            {
                "name": "boundary",
                "facts": {"confidence": 0.70, "threshold": 0.70},
                "expected": "PROCESS",
            },
            {
                "name": "missing",
                "facts": {"confidence": None, "threshold": 0.70},
                "expected": "NEED_INFORMATION",
            },
        ]
        self.assertEqual(check_decision_table(scenarios), [])

    def test_checker_detects_wrong_expected_decision(self):
        scenarios = [
            {
                "name": "normal",
                "facts": {"confidence": 0.85, "threshold": 0.70},
                "expected": "REJECT",
            }
        ]
        self.assertTrue(check_decision_table(scenarios))


if __name__ == "__main__":
    unittest.main()
