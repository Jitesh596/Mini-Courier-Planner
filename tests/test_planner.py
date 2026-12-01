import unittest

import _bootstrap  # noqa: F401
from courier_planner.graph import build_graph
from courier_planner.models import Parcel
from courier_planner.planner import create_delivery_plan, plan_to_dict


class IntegratedPlannerTests(unittest.TestCase):
    def test_full_workflow_integrates_all_components(self):
        parcels = [
            Parcel("P1", "One", "D1", 2.0, 5, 3, 10),
            Parcel("P2", "Two", "D2", 3.0, 4, 5, 20),
            Parcel("P3", "Three", "D3", 4.0, 2, 8, 30),
        ]
        graph = build_graph(
            ["DEPOT", "D1", "D2", "D3"],
            [
                {"from": "DEPOT", "to": "D1", "distance_km": 2},
                {"from": "D1", "to": "D2", "distance_km": 2},
                {"from": "D2", "to": "D3", "distance_km": 2},
                {"from": "D3", "to": "DEPOT", "distance_km": 4},
            ],
        )
        plan = create_delivery_plan(parcels, graph, "DEPOT", capacity_kg=5.0)
        self.assertEqual(plan.packing.total_reward_points, 30)
        self.assertAlmostEqual(plan.packing.total_weight_kg, 5.0)
        self.assertEqual(set(plan.route.delivery_order), {"D1", "D2"})
        self.assertEqual(len(plan.rejected_parcels), 1)
        payload = plan_to_dict(plan)
        self.assertIn("total_distance_km", payload)

    def test_unknown_destination_is_reported(self):
        parcel = Parcel("P1", "One", "MISSING", 1.0, 1, 10, 1)
        graph = build_graph(["DEPOT", "D1"], [{"from": "DEPOT", "to": "D1", "distance_km": 1}])
        with self.assertRaises(ValueError):
            create_delivery_plan([parcel], graph, "DEPOT", 5.0)


if __name__ == "__main__":
    unittest.main()
