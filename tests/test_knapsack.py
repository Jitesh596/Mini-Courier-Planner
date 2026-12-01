import unittest

import _bootstrap  # noqa: F401
from courier_planner.knapsack import solve_knapsack
from courier_planner.models import Parcel


class KnapsackTests(unittest.TestCase):
    def test_finds_optimal_selection(self):
        parcels = [
            Parcel("A", "A", "D1", 2.0, 3, 8, 3),
            Parcel("B", "B", "D2", 3.0, 4, 5, 4),
            Parcel("C", "C", "D3", 4.0, 5, 2, 5),
        ]
        result = solve_knapsack(parcels, capacity_kg=5.0)
        self.assertEqual({p.parcel_id for p in result.selected_parcels}, {"A", "B"})
        self.assertEqual(result.total_reward_points, 7)
        self.assertAlmostEqual(result.total_weight_kg, 5.0)

    def test_parcel_heavier_than_capacity_is_not_selected(self):
        parcel = Parcel("A", "A", "D1", 2.0, 5, 1, 100)
        result = solve_knapsack([parcel], capacity_kg=1.0)
        self.assertEqual(result.selected_parcels, ())
        self.assertEqual(result.total_reward_points, 0)

    def test_rejects_negative_capacity(self):
        with self.assertRaises(ValueError):
            solve_knapsack([], capacity_kg=-1)


if __name__ == "__main__":
    unittest.main()
