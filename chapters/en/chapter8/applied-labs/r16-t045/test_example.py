import copy
import unittest
from example import SCENARIOS, check_decision_table, decide_debugging_action


class TestDebuggingDecisionAdapter(unittest.TestCase):
    def test_published_scenarios_pass_with_local_adapter(self):
        check_decision_table(SCENARIOS)
        self.assertEqual(len(SCENARIOS), 3)

    def test_custom_callable_adapter_injection(self):
        custom_adapter = lambda sig: {"known_issue": True, "solution": "CUSTOM_FIX"}
        decision = decide_debugging_action(
            {"error_signature": "ANY_ERR", "minimal_repro": True},
            lookup_service=custom_adapter,
        )
        self.assertEqual(decision, "CUSTOM_FIX")

    def test_tampered_decision_fails_checker(self):
        tampered = copy.deepcopy(SCENARIOS)
        tampered[1]["expected_decision"] = "GATHER_MINIMAL_REPRO"
        with self.assertRaises(AssertionError):
            check_decision_table(tampered)


if __name__ == "__main__":
    unittest.main()
