# Final Capstone Report – Mini-Courier Planner

## 1. Introduction

The Mini-Courier Planner is a Python prototype that combines algorithmic techniques to plan a single courier trip. It prioritizes parcel records, selects a feasible parcel set, creates a route through selected delivery locations, and measures the runtime of major algorithmic components.

## 2. Objectives achieved

- Implemented a stable Merge Sort for priority and deadline ordering.
- Implemented exact 0/1 Knapsack Dynamic Programming for one-trip packing by reward points.
- Implemented Dijkstra's shortest-path algorithm on an undirected weighted adjacency-list graph.
- Implemented a Nearest Neighbor TSP heuristic that uses Dijkstra distances to choose the next delivery location and returns to the depot.
- Added automated unit tests and repeatable performance benchmarks.
- Prepared a CSV benchmark report, runtime chart, sample console evidence, and JSON plan output.

## 3. System inputs and outputs

**Inputs:** `data/parcels.csv`, `data/delivery_graph.json`, and courier capacity (default 15 kg).

**Outputs:** priority-sorted parcels, selected and rejected parcels, total packed weight, unused capacity, total reward points, delivery order, expanded road path, and total route distance. The plan is saved to `results/plan_summary.json`.

## 4. Algorithm integration

The system first validates the parcel and graph data. Merge Sort creates a priority ordering. Knapsack selects the maximum-reward subset within the weight capacity. The destinations of selected parcels become the route's required stops. Dijkstra computes shortest paths, and the nearest-neighbor heuristic repeatedly chooses the closest unvisited stop. The path returns to the depot after the final delivery.

## 5. Testing and performance

Automated tests are located in `tests/`. They validate sorting, knapsack selection, shortest paths, route generation, invalid graph data, and the complete workflow. The performance benchmark measures four components at multiple input sizes and writes a CSV file and chart under `results/`.

To repeat the tests and benchmark on the submission machine, use the commands in the root README. Runtime values are hardware- and environment-dependent.

## 6. Limitations and future enhancements

The sample data is simulated. The project models a single vehicle and one trip. The nearest-neighbor TSP heuristic is not guaranteed to find the optimal route. Future work could add multiple vehicles, package dimensions, traffic-aware travel times, delivery time windows, shortest-path caching, and stronger route-improvement heuristics.

## 7. Conclusion

The project demonstrates how sorting, dynamic programming, shortest-path graph algorithms, and approximation techniques can be integrated into a single application. It also includes testing, performance measurement, documentation, and reproducible sample inputs to support the five assessment phases.
