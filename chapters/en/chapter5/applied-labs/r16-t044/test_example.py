import copy
import unittest
from example import SCENARIOS, check_decision_table, evaluate_dataset_strategy


class TestDatasetDecisionExample(unittest.TestCase):
    def test_published_three_scenarios_and_invariants(self):
        check_decision_table(SCENARIOS)
        self.assertEqual(len(SCENARIOS), 3)

    def test_state_trace_steps(self):
        decision, trace = evaluate_dataset_strategy({"hub_id": "squad", "dataset_gb": 0.1, "ram_gb": 16.0})
        self.assertEqual(decision, "STANDARD_LOAD_DATASET")
        self.assertEqual([t["step"] for t in trace], ["validate_inputs", "memory_check", "final_decision"])
        self.assertEqual(trace[-1]["decision"], decision)

        missing_dec, missing_trace = evaluate_dataset_strategy({"hub_id": "squad"})
        self.assertEqual(missing_dec, "REQUEST_MISSING_FACTS")
        self.assertEqual([t["step"] for t in missing_trace], ["validate_inputs", "final_decision"])

    def test_tampered_decision_fails_checker(self):
        tampered = copy.deepcopy(SCENARIOS)
        tampered[0]["expected_decision"] = "ENABLE_STREAMING"
        with self.assertRaises(AssertionError):
            check_decision_table(tampered)


if __name__ == "__main__":
    unittest.main()
