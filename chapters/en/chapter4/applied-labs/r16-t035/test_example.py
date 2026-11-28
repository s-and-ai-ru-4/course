import unittest

from example import (
    decide_upload,
    check_decision_table,
    DECISION_TABLE,
)


class TestUploadDecision(unittest.TestCase):

    def test_normal_case(self):
        result = decide_upload(1.0, True)
        self.assertEqual(result, "UPLOAD_FILE")

    def test_boundary_case(self):
        result = decide_upload(5.1, True)
        self.assertEqual(result, "GIT_LFS")

    def test_missing_information(self):
        result = decide_upload(None, True)
        self.assertEqual(result, "NEED_INFORMATION")

    def test_decision_table_passes(self):
        check_decision_table()

    def test_checker_catches_wrong_decision(self):

        wrong_table = [
            {
                "name": "Intentional incorrect decision",
                "size_gb": 1.0,
                "authenticated": True,
                "expected": "GIT_LFS",
            }
        ]

        with self.assertRaises(AssertionError):
            check_decision_table(wrong_table)


if __name__ == "__main__":
    unittest.main()
