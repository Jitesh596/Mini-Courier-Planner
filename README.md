# Mini-Courier Planner

**Course:** Design & Analysis of Algorithms (ETCCDA302)  
**Assignment:** Capstone Assignment – Mini-Courier Planner  
**Language:** Python 3.10+  
**Assessment:** Individual, coding-based project

## 1. Problem statement

A courier service receives parcels that must be prioritized, packed within a vehicle's weight capacity, and delivered to several locations. This project models that workflow with a weighted road graph. It combines sorting, dynamic programming, shortest-path graph processing, and a TSP approximation in one runnable Python application.

The application:

1. Prioritizes parcels by priority (highest first), then by nearest deadline, then by reward points.
2. Uses 0/1 Knapsack Dynamic Programming to select the maximum-reward parcel set that fits in one trip.
3. Uses Dijkstra's algorithm to find shortest road paths between locations.
4. Uses a Nearest Neighbor TSP heuristic to choose the next delivery location and create a round trip back to the depot.
5. Runs repeatable performance experiments and creates a runtime chart.

## 2. Technology stack

- **Python 3.10 or newer:** application logic, data processing, algorithms, and tests.
- **CSV:** parcel input data.
- **JSON:** road-network graph input and plan output.
- **Matplotlib:** optional chart generation for the performance phase.
- **unittest:** automated correctness tests from the Python standard library.

The core planner, algorithms, and tests use only the Python standard library. Matplotlib is used to generate the benchmark chart.

## 3. Folder structure

```text
Mini-Courier-Planner/
├── Screenshot/
│   ├── README.md
│   ├── sample_run.png
│   └── runtime_chart.png
├── data/
│   ├── delivery_graph.json
│   └── parcels.csv
├── docs/
│   ├── ALGORITHM_ANALYSIS.md
│   ├── FINAL_REPORT.md
│   ├── PROJECT_DESIGN.md
│   ├── TESTING_REPORT.md
│   └── VIVA_PREPARATION.md
├── results/
│   ├── plan_summary.json
│   ├── runtime_chart.png
│   ├── runtime_comparison.csv
│   └── sample_run.txt
├── src/
│   └── courier_planner/
│       ├── __init__.py
│       ├── graph.py
│       ├── io_utils.py
│       ├── knapsack.py
│       ├── models.py
│       ├── performance.py
│       ├── planner.py
│       └── sorting.py
├── tests/
│   ├── __init__.py
│   ├── _bootstrap.py
│   ├── test_graph.py
│   ├── test_knapsack.py
│   ├── test_planner.py
│   └── test_sorting.py
├── .gitignore
├── main.py
├── README.md
└── requirements.txt
```

## 4. Requirements and setup

Install **Python 3.10+**. Open a terminal in the project root.

### Windows PowerShell

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
py main.py
```

If PowerShell blocks activation, you can run the project without activating the environment:

```powershell
py -m pip install -r requirements.txt
py main.py
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
```

## 5. Run the application

The default command reads `data/parcels.csv` and `data/delivery_graph.json`, uses a 15 kg capacity, prints the plan, and writes `results/plan_summary.json` and `results/sample_run.txt`.

```bash
python main.py
```

Change the parcel capacity:

```bash
python main.py --capacity 12
```

Use another dataset or override the depot:

```bash
python main.py --parcels data/parcels.csv --graph data/delivery_graph.json --depot DEPOT
```

Run the performance experiments and regenerate the chart:

```bash
python main.py --benchmark
```

Change the number of benchmark repetitions:

```bash
python main.py --benchmark --repeats 5
```

The benchmark command writes `results/runtime_comparison.csv` and `results/runtime_chart.png`.

## 6. Run automated tests

From the project root:

```bash
python -m unittest discover -s tests -v
```

The tests cover sorting order and stability, knapsack optimality, shortest paths, route construction, error handling, and the integrated workflow.

## 7. Algorithm mapping and complexity

| Assignment requirement | Implementation | Purpose | Time complexity |
|---|---|---|---|
| Sorting | Stable Merge Sort | Parcel priority and deadline ordering | O(n log n) |
| Dynamic Programming | 0/1 Knapsack | Maximum reward under weight capacity | O(nW) |
| Shortest path | Dijkstra with min-heap | Shortest road path | O((V + E) log V) |
| Route approximation | Nearest Neighbor TSP heuristic using Dijkstra | Order delivery stops and return to depot | O(k(V + E) log V) for k delivery stops |

`W` is the capacity measured in grams in the DP table, `V` is the number of graph vertices, `E` is the number of graph edges, and `k` is the number of unique delivery locations.

## 8. Input data format

### `data/parcels.csv`

| Column | Meaning |
|---|---|
| `parcel_id` | Unique parcel identifier |
| `recipient` | Receiver name (sample data) |
| `destination` | Graph node ID |
| `weight_kg` | Parcel weight in kilograms |
| `priority` | Integer from 1 (low) to 5 (urgent) |
| `deadline_hours` | Simulated hours remaining until deadline |
| `reward_points` | Value maximized by the knapsack algorithm |

### `data/delivery_graph.json`

The JSON file contains a `depot`, a list of `nodes`, and an `edges` list. Every edge has `from`, `to`, and `distance_km`. Edges are treated as undirected. All edge distances must be non-negative.

## 9. Important design assumptions

- The sample delivery graph and parcel records are simulated for academic demonstration; they are not live road or customer data.
- The courier makes one trip with a fixed weight capacity.
- Each parcel is indivisible and can be selected at most once.
- Knapsack maximizes `reward_points`; Merge Sort separately prioritizes parcels by priority and deadline. These are deliberately separate objectives.
- Multiple parcels with the same destination require only one route stop.
- The route returns to the depot after the selected deliveries.
- Nearest Neighbor is a heuristic. It creates a valid route for the supplied connected graph but does not guarantee the globally shortest TSP tour.
- Distances are illustrative kilometres. No live map, traffic, or time-window service is connected.

## 10. Assessment phase checklist

- [x] **Phase 1 – Courier Problem Design and Planning:** problem definition, parcel attributes, graph format, algorithm selection, and integrated workflow are documented in `docs/PROJECT_DESIGN.md`.
- [x] **Phase 2 – Package Prioritization and Box Filling:** Merge Sort, 0/1 Knapsack DP, selected parcel output, and capacity calculation are implemented.
- [x] **Phase 3 – Route Maker and Graph Processing:** graph representation, Dijkstra shortest paths, nearest-neighbor route sequence, and route-length calculation are implemented.
- [x] **Phase 4 – Performance Testing and Optimization:** repeatable synthetic benchmarks, CSV measurements, runtime chart, and optimization discussion are provided.
- [x] **Phase 5 – Final Report and Demonstration:** report, test evidence, sample output, chart, screenshots folder, and viva preparation are included.

## 11. Suggested demonstration sequence

1. Explain the parcel fields and graph representation.
2. Run `python main.py` and show the Merge Sort order.
3. Explain the DP table concept and why the selected parcels fit the capacity.
4. Trace one Dijkstra shortest path on the sample graph.
5. Explain how nearest-neighbor chooses the next unvisited delivery location.
6. Run `python -m unittest discover -s tests -v`.
7. Run `python main.py --benchmark` and explain the generated CSV and chart.

**Academic note:** Review the code and be prepared to explain and modify it during the demonstration. The assignment brief explicitly evaluates understanding, tracing, complexity analysis, and error correction—not only whether the program runs.
#   M i n i - C o u r i e r - P l a n n e r  
 