import unittest

from example import count_parameters


class TestParameterCounting(unittest.TestCase):

    def test_normal_case(self):
        manifest = {
            "encoder": 100,
            "head": 20,
        }

        result = count_parameters(
            manifest,
            freeze_prefixes=("encoder",)
        )

        self.assertEqual(result["total_parameters"], 120)
        self.assertEqual(result["trainable_parameters"], 20)
        self.assertEqual(result["unmatched_freeze_prefixes"], [])

    def test_no_freezing(self):
        manifest = {
            "encoder": 100,
            "head": 20,
        }

        result = count_parameters(manifest)

        self.assertEqual(result["total_parameters"], 120)
        self.assertEqual(result["trainable_parameters"], 120)

    def test_zero_parameters(self):
        manifest = {
            "encoder": 0,
            "head": 0,
        }

        result = count_parameters(
            manifest,
            freeze_prefixes=("encoder",)
        )

        self.assertEqual(result["total_parameters"], 0)
        self.assertEqual(result["trainable_parameters"], 0)

    def test_nested_prefix(self):
        manifest = {
            "encoder.layer1": 50,
            "encoder.layer2": 50,
            "head": 20,
        }

        result = count_parameters(
            manifest,
            freeze_prefixes=("encoder",)
        )

        self.assertEqual(result["total_parameters"], 120)
        self.assertEqual(result["trainable_parameters"], 20)

    def test_unmatched_prefix(self):
        manifest = {
            "encoder": 100,
            "head": 20,
        }

        result = count_parameters(
            manifest,
            freeze_prefixes=("decoder",)
        )

        self.assertEqual(result["total_parameters"], 120)
        self.assertEqual(result["trainable_parameters"], 120)
        self.assertEqual(
            result["unmatched_freeze_prefixes"],
            ["decoder"]
        )


if __name__ == "__main__":
    unittest.main()
