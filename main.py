"""Command-line entry point for the Mini-Courier Planner."""

import argparse
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from courier_planner.io_utils import load_graph_json, load_parcels_csv, save_json  # noqa: E402
from courier_planner.performance import create_runtime_chart, run_benchmarks  # noqa: E402
from courier_planner.planner import create_delivery_plan, plan_to_dict  # noqa: E402


def format_plan(plan: object, parcel_count: int) -> str:
    packing = plan.packing
    route = plan.route
    lines = [
        "=" * 68,
        "                 MINI-COURIER PLANNER",
        "=" * 68,
        f"Input parcels           : {parcel_count}",
        f"Parcel capacity         : {packing.capacity_kg:.2f} kg",
        "",
        "1. PARCEL PRIORITIZATION (Merge Sort)",
        "   ID      Priority   Deadline (h)   Weight (kg)   Reward",
        "   " + "-" * 60,
    ]
    for parcel in plan.sorted_parcels:
        lines.append(
            f"   {parcel.parcel_id:<7} {parcel.priority:^8} {parcel.deadline_hours:^14} "
            f"{parcel.weight_kg:^13.2f} {parcel.reward_points:>6}"
        )

    lines.extend([
        "",
        "2. OPTIMAL BOX FILLING (0/1 Knapsack DP)",
        "   Selected parcels:",
    ])
    if packing.selected_parcels:
        for parcel in packing.selected_parcels:
            lines.append(
                f"   - {parcel.parcel_id}: {parcel.recipient}, destination {parcel.destination}, "
                f"{parcel.weight_kg:.2f} kg, {parcel.reward_points} points"
            )
    else:
        lines.append("   - No parcel fits the selected capacity.")

    lines.extend([
        f"   Total packed weight   : {packing.total_weight_kg:.2f} kg",
        f"   Unused capacity       : {packing.unused_capacity_kg:.2f} kg",
        f"   Total reward points   : {packing.total_reward_points}",
        f"   Not selected          : {len(plan.rejected_parcels)} parcel(s)",
        "",
        "3. DELIVERY ROUTE (Dijkstra + Nearest Neighbor TSP)",
        f"   Delivery order        : {' -> '.join(route.delivery_order) if route.delivery_order else 'No delivery stops'}",
        f"   Travel path           : {' -> '.join(route.route_nodes)}",
        f"   Total route distance  : {route.total_distance_km:.2f} km",
        f"   Return to depot       : {'Yes' if route.returns_to_depot else 'No'}",
        "",
        "Plan saved to results/plan_summary.json",
        "=" * 68,
    ])
    return "\n".join(lines)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Prioritize parcels, optimize one-trip packing, and plan a courier route."
    )
    parser.add_argument("--capacity", type=float, default=15.0, help="Courier bag capacity in kg (default: 15)")
    parser.add_argument("--depot", default=None, help="Override the depot node in the graph JSON")
    parser.add_argument("--parcels", type=Path, default=PROJECT_ROOT / "data" / "parcels.csv")
    parser.add_argument("--graph", type=Path, default=PROJECT_ROOT / "data" / "delivery_graph.json")
    parser.add_argument("--benchmark", action="store_true", help="Run runtime experiments and generate a chart")
    parser.add_argument("--repeats", type=int, default=3, help="Benchmark repetitions (default: 3)")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    try:
        parcels = load_parcels_csv(args.parcels)
        graph, graph_depot = load_graph_json(args.graph)
        depot = args.depot or graph_depot
        plan = create_delivery_plan(parcels, graph, depot, args.capacity)

        output_text = format_plan(plan, len(parcels))
        print(output_text)
        save_json(PROJECT_ROOT / "results" / "plan_summary.json", plan_to_dict(plan))
        (PROJECT_ROOT / "results" / "sample_run.txt").write_text(output_text + "\n", encoding="utf-8")

        if args.benchmark:
            benchmark_csv = PROJECT_ROOT / "results" / "runtime_comparison.csv"
            chart_png = PROJECT_ROOT / "results" / "runtime_chart.png"
            rows = run_benchmarks(benchmark_csv, repeats=args.repeats)
            create_runtime_chart(benchmark_csv, chart_png)
            print(f"\nBenchmark rows saved: {len(rows)}")
            print(f"Runtime CSV: {benchmark_csv.relative_to(PROJECT_ROOT)}")
            print(f"Runtime chart: {chart_png.relative_to(PROJECT_ROOT)}")

        return 0
    except (OSError, ValueError, KeyError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
