# Phase 4 – Performance Testing and Optimization

## 1. Test strategy

The project uses Python's built-in `unittest` framework. Tests are organized by algorithm and integration component.

| Test file | Coverage |
|---|---|
| `tests/test_sorting.py` | Priority/deadline ordering, stability, empty and single-item input |
| `tests/test_knapsack.py` | Optimal subset, overweight parcel, negative capacity validation |
| `tests/test_graph.py` | Dijkstra shortest path, unreachable node, nearest-neighbor tour, negative-edge validation |
| `tests/test_planner.py` | Full algorithm integration and unknown-destination validation |

Run all tests with:

```bash
python -m unittest discover -s tests -v
```

## 2. Sample data test

The included sample uses 12 parcels, five delivery locations (`D1`–`D5`), one depot (`DEPOT`), and a default courier capacity of 15 kg. All distances are illustrative kilometres. The expected output is saved in `results/sample_run.txt`, and the machine-readable plan is saved in `results/plan_summary.json`.

## 3. Performance experiment

Run:

```bash
python main.py --benchmark --repeats 3
```

The benchmark program records the median of repeated calls and writes:

- `results/runtime_comparison.csv`
- `results/runtime_chart.png`

Input sizes used by the benchmark:

| Component | Input sizes |
|---|---|
| Merge Sort | 100, 500, 1,000, 2,000 parcels |
| 0/1 Knapsack DP | 10, 25, 40, 60 parcels; 12 kg capacity |
| Dijkstra | 50, 100, 200, 400 graph nodes |
| Nearest Neighbor TSP | 10, 20, 30, 40 delivery locations |

Synthetic records are generated with a fixed random seed to make test inputs reproducible. The measured time can still vary between machines and runs.

## 4. Optimization discussion

- Merge Sort avoids the quadratic worst-case behavior of a simple nested-loop sorting method.
- Dijkstra uses a min-heap rather than scanning all unvisited vertices for the next minimum distance.
- The route heuristic runs Dijkstra once per selected stop and uses the returned distance map to compare all remaining stops in that iteration.
- Parcel weight is converted to grams to use integer DP capacities and avoid floating-point table indexes.
- For a much larger capacity, the knapsack DP table may use substantial memory. A memory-optimized one-dimensional DP or a different optimization model could be investigated, with careful reconstruction handling.
- For larger road networks, shortest-path caching, a stronger TSP heuristic, or an optimization solver could reduce route distance or computation time.

## 5. Known limitations

The route is a nearest-neighbor approximation and may not be the globally shortest route. Sample road distances are static and do not account for traffic, road closures, time windows, or service duration. One vehicle and one trip are modeled. The project is intended to demonstrate the required algorithms, not operate as a production dispatch system.
