"""Repeatable runtime experiments for the major algorithmic components."""

import csv
import random
import statistics
import time
from pathlib import Path
from collections.abc import Callable

from .graph import build_graph, nearest_neighbor_tsp, shortest_path
from .knapsack import solve_knapsack
from .models import Parcel
from .sorting import merge_sort_parcels


def _average_runtime(operation: Callable[[], object], repeats: int) -> float:
    # One unrecorded warm-up reduces first-call/import/cache effects.
    operation()
    samples: list[float] = []
    for _ in range(repeats):
        start = time.perf_counter()
        operation()
        samples.append(time.perf_counter() - start)
    return statistics.median(samples)


def _synthetic_parcels(count: int, seed: int) -> list[Parcel]:
    rng = random.Random(seed)
    return [
        Parcel(
            parcel_id=f"B{index:04d}",
            recipient=f"Benchmark Recipient {index}",
            destination=f"D{index % 12 + 1}",
            weight_kg=round(rng.uniform(0.2, 2.5), 3),
            priority=rng.randint(1, 5),
            deadline_hours=rng.randint(1, 72),
            reward_points=rng.randint(10, 200),
        )
        for index in range(count)
    ]


def _synthetic_graph(delivery_count: int, seed: int) -> tuple[dict[str, dict[str, float]], list[str]]:
    rng = random.Random(seed)
    nodes = ["DEPOT"] + [f"D{index:03d}" for index in range(1, delivery_count + 1)]
    edges: list[dict[str, object]] = []
    # A chain guarantees connectivity.
    for index in range(len(nodes) - 1):
        edges.append({"from": nodes[index], "to": nodes[index + 1], "distance_km": round(rng.uniform(1, 12), 2)})
    # Add shortcuts to make the graph more road-network-like.
    possible_edges = [(a, b) for i, a in enumerate(nodes) for b in nodes[i + 1:]]
    rng.shuffle(possible_edges)
    extra_count = min(len(possible_edges), delivery_count * 2)
    for source, target in possible_edges[:extra_count]:
        edges.append({"from": source, "to": target, "distance_km": round(rng.uniform(1, 18), 2)})
    return build_graph(nodes, edges), nodes


def run_benchmarks(output_csv: str | Path, repeats: int = 3) -> list[dict[str, object]]:
    """Measure sorting, knapsack, Dijkstra, and nearest-neighbor route planning.

    Each result is the median of `repeats` wall-clock measurements. The
    synthetic data is deterministic so the experiment can be repeated.
    """
    if repeats < 1:
        raise ValueError("repeats must be at least 1")

    rows: list[dict[str, object]] = []

    for size in (100, 500, 1000, 2000):
        parcels = _synthetic_parcels(size, seed=1000 + size)
        seconds = _average_runtime(lambda: merge_sort_parcels(parcels), repeats)
        rows.append({"algorithm": "Merge Sort", "input_size": size, "median_seconds": f"{seconds:.8f}", "repeats": repeats})

    for size in (10, 25, 40, 60):
        parcels = _synthetic_parcels(size, seed=2000 + size)
        seconds = _average_runtime(lambda: solve_knapsack(parcels, capacity_kg=12.0), repeats)
        rows.append({"algorithm": "0/1 Knapsack DP", "input_size": size, "median_seconds": f"{seconds:.8f}", "repeats": repeats})

    for size in (50, 100, 200, 400):
        graph, nodes = _synthetic_graph(size - 1, seed=3000 + size)
        seconds = _average_runtime(lambda: shortest_path(graph, nodes[0], nodes[-1]), repeats)
        rows.append({"algorithm": "Dijkstra", "input_size": size, "median_seconds": f"{seconds:.8f}", "repeats": repeats})

    for size in (10, 20, 30, 40):
        graph, nodes = _synthetic_graph(size, seed=4000 + size)
        delivery_nodes = nodes[1:]
        seconds = _average_runtime(lambda: nearest_neighbor_tsp(graph, "DEPOT", delivery_nodes), repeats)
        rows.append({"algorithm": "Nearest Neighbor TSP", "input_size": size, "median_seconds": f"{seconds:.8f}", "repeats": repeats})

    target = Path(output_csv)
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("w", encoding="utf-8", newline="") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=["algorithm", "input_size", "median_seconds", "repeats"])
        writer.writeheader()
        writer.writerows(rows)
    return rows


def create_runtime_chart(input_csv: str | Path, output_png: str | Path) -> None:
    """Create a four-panel runtime chart from the benchmark CSV."""
    import matplotlib.pyplot as plt

    grouped: dict[str, list[tuple[int, float]]] = {}
    with Path(input_csv).open("r", encoding="utf-8", newline="") as csv_file:
        for row in csv.DictReader(csv_file):
            grouped.setdefault(row["algorithm"], []).append(
                (int(row["input_size"]), float(row["median_seconds"]))
            )

    figure, axes = plt.subplots(2, 2, figsize=(12, 8))
    for axis, (algorithm, values) in zip(axes.flat, grouped.items()):
        values.sort(key=lambda item: item[0])
        x_values = [item[0] for item in values]
        y_values = [item[1] for item in values]
        axis.plot(x_values, y_values, marker="o")
        axis.set_title(algorithm)
        axis.set_xlabel("Input size")
        axis.set_ylabel("Median runtime (seconds)")
        axis.grid(True, alpha=0.3)
    figure.suptitle("Mini-Courier Planner: Algorithm Runtime Comparison")
    figure.tight_layout()
    target = Path(output_png)
    target.parent.mkdir(parents=True, exist_ok=True)
    figure.savefig(target, dpi=160, bbox_inches="tight")
    plt.close(figure)
