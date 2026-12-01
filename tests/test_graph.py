import math
import unittest

import _bootstrap  # noqa: F401
from courier_planner.graph import build_graph, nearest_neighbor_tsp, shortest_path


class GraphAlgorithmTests(unittest.TestCase):
    def setUp(self):
        self.graph = build_graph(
            ["A", "B", "C", "D"],
            [
                {"from": "A", "to": "B", "distance_km": 1},
                {"from": "B", "to": "C", "distance_km": 2},
                {"from": "A", "to": "C", "distance_km": 10},
                {"from": "C", "to": "D", "distance_km": 1},
            ],
        )

    def test_dijkstra_returns_shortest_path(self):
        distance, path = shortest_path(self.graph, "A", "C")
        self.assertEqual(distance, 3)
        self.assertEqual(path, ["A", "B", "C"])

    def test_unreachable_node(self):
        graph = build_graph(["A", "B", "Z"], [{"from": "A", "to": "B", "distance_km": 1}])
        distance, path = shortest_path(graph, "A", "Z")
        self.assertTrue(math.isinf(distance))
        self.assertEqual(path, [])

    def test_nearest_neighbor_visits_all_destinations_and_returns(self):
        result = nearest_neighbor_tsp(self.graph, "A", ["B", "C", "D"])
        self.assertEqual(set(result.delivery_order), {"B", "C", "D"})
        self.assertEqual(result.route_nodes[0], "A")
        self.assertEqual(result.route_nodes[-1], "A")
        self.assertGreater(result.total_distance_km, 0)

    def test_negative_edge_is_rejected(self):
        with self.assertRaises(ValueError):
            build_graph(["A", "B"], [{"from": "A", "to": "B", "distance_km": -1}])


if __name__ == "__main__":
    unittest.main()
