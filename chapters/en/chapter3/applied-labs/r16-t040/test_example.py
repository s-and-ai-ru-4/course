import unittest
from example import APPLIED_QUESTIONS, simulate_optimizer_steps, verify_applied_questions


class TestGradientAccumulationAccounting(unittest.TestCase):
    def test_ten_batches_accum_four_and_zero_batches(self):
        self.assertEqual(simulate_optimizer_steps(10, 4), [4, 8, 10])
        self.assertEqual(simulate_optimizer_steps(0, 4), [])

    def test_exact_multiple_boundary(self):
        self.assertEqual(simulate_optimizer_steps(8, 4), [4, 8])
        self.assertEqual(simulate_optimizer_steps(1, 4), [1])

    def test_three_applied_questions_and_checks(self):
        self.assertEqual(len(APPLIED_QUESTIONS), 3)
        verify_applied_questions()

    def test_invalid_inputs_raise(self):
        with self.assertRaises(ValueError):
            simulate_optimizer_steps(-1, 4)
        with self.assertRaises(ValueError):
            simulate_optimizer_steps(10, 0)


if __name__ == "__main__":
    unittest.main()
