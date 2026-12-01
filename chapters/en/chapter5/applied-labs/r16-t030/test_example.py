import copy
import unittest

from example import DEFAULT_RECORDS, filter_and_project


class DatasetSelectionScenarioTests(unittest.TestCase):
    def setUp(self) -> None:
        self.records = [dict(row) for row in DEFAULT_RECORDS]

    def test_q1_predict_output_inclusive_threshold(self) -> None:
        """Q1 (Predict output): score >= 5 projected to 'id' yields ['id2', 'id3'] in order."""
        result = filter_and_project(self.records, min_score=5, column="id", inclusive=True)
        self.assertEqual(result, ["id2", "id3"])

    def test_q2_diagnose_failure_source_immutability_preserved(self) -> None:
        """Q2 (Diagnose failure): source list and dicts must remain unmutated."""
        snapshot = copy.deepcopy(self.records)
        result = filter_and_project(self.records, min_score=5, column="id", inclusive=True)
        self.assertEqual(self.records, snapshot)
        self.assertIsNot(result, self.records)

    def test_q3_choose_boundary_policy_inclusive_vs_strict(self) -> None:
        """Q3 (Boundary policy): inclusive >= 5 keeps boundary rows; strict > 5 drops them."""
        inclusive_out = filter_and_project(self.records, min_score=5, column="id", inclusive=True)
        strict_out = filter_and_project(self.records, min_score=5, column="id", inclusive=False)
        self.assertEqual(inclusive_out, ["id2", "id3"])
        self.assertEqual(strict_out, [])

    def test_empty_records_returns_empty_list(self) -> None:
        self.assertEqual(filter_and_project([], min_score=5, column="id"), [])

    def test_missing_key_raises_key_error(self) -> None:
        with self.assertRaises(KeyError):
            filter_and_project([{"id": "id1"}], min_score=5, column="id")
        with self.assertRaises(KeyError):
            filter_and_project([{"score": 5}], min_score=5, column="id")

    def test_invalid_types_raise_type_error(self) -> None:
        with self.assertRaises(TypeError):
            filter_and_project(self.records, min_score=True, column="id")  # type: ignore[arg-type]
        with self.assertRaises(TypeError):
            filter_and_project([{"id": "id1", "score": "5"}], min_score=5, column="id")


if __name__ == "__main__":
    unittest.main()
