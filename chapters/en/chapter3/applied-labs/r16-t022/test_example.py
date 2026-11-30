import unittest

from example import MeanImputer


class TestMeanImputer(unittest.TestCase):

    def test_training_mean_and_validation(self):
        imputer = MeanImputer()
        imputer.fit([2, None, 4])

        self.assertEqual(imputer.mean, 3)
        self.assertEqual(imputer.transform([100, None]), [100, 3])

    def test_single_valid_value(self):
        imputer = MeanImputer()
        imputer.fit([5])

        self.assertEqual(imputer.mean, 5)
        self.assertEqual(imputer.transform([None]), [5])

    def test_all_missing_training_data(self):
        imputer = MeanImputer()

        with self.assertRaises(ValueError):
            imputer.fit([None, None])

    def test_transform_before_fit(self):
        imputer = MeanImputer()

        with self.assertRaises(ValueError):
            imputer.transform([100, None])


if __name__ == "__main__":
    unittest.main()
