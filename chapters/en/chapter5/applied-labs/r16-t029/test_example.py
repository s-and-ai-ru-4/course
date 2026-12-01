import unittest

from example import is_inside_geofence, run_controlled_comparison


class GeofenceEvaluationTests(unittest.TestCase):
    def test_interior_point_is_inside(self) -> None:
        self.assertTrue(is_inside_geofence(15, 75))

    def test_boundary_points_are_inclusive(self) -> None:
        self.assertTrue(is_inside_geofence(10, 70))
        self.assertTrue(is_inside_geofence(20, 80))

    def test_outside_point_is_false(self) -> None:
        self.assertFalse(is_inside_geofence(21, 75))
        self.assertFalse(is_inside_geofence(15, 81))

    def test_invalid_latitude_100_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            is_inside_geofence(100, 75)

    def test_invalid_longitude_and_non_finite_rejected(self) -> None:
        with self.assertRaises(ValueError):
            is_inside_geofence(15, 181)
        with self.assertRaises(ValueError):
            is_inside_geofence(float("nan"), 75)

    def test_non_numeric_coordinates_raise_type_error(self) -> None:
        with self.assertRaises(TypeError):
            is_inside_geofence("15", 75)  # type: ignore[arg-type]
        with self.assertRaises(TypeError):
            is_inside_geofence(True, 75)  # type: ignore[arg-type]

    def test_controlled_comparison_across_three_batch_sizes(self) -> None:
        summaries = run_controlled_comparison((10, 100, 1000))
        self.assertEqual([s.batch_size for s in summaries], [10, 100, 1000])
        for summary in summaries:
            self.assertEqual(summary.records_processed, summary.batch_size)
            self.assertEqual(summary.correct_classifications, summary.records_processed)
            self.assertEqual(summary.inside_count + summary.outside_count, summary.records_processed)
            self.assertGreaterEqual(summary.elapsed_ms, 0.0)


if __name__ == "__main__":
    unittest.main()
