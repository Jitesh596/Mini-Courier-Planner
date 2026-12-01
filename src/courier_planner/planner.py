"""Integration layer joining sorting, knapsack, and route planning."""

from dataclasses import dataclass
from collections.abc import Sequence

from .graph import Graph, RouteResult, nearest_neighbor_tsp
from .knapsack import KnapsackResult, solve_knapsack
from .models import Parcel
from .sorting import merge_sort_parcels


@dataclass(frozen=True)
class DeliveryPlan:
    sorted_parcels: tuple[Parcel, ...]
    packing: KnapsackResult
    rejected_parcels: tuple[Parcel, ...]
    route: RouteResult


def create_delivery_plan(
    parcels: Sequence[Parcel],
    graph: Graph,
    depot: str,
    capacity_kg: float,
) -> DeliveryPlan:
    """Run the complete courier-planning workflow."""
    if depot not in graph:
        raise ValueError(f"Depot '{depot}' does not exist in the graph")

    parcel_ids = [parcel.parcel_id for parcel in parcels]
    if len(parcel_ids) != len(set(parcel_ids)):
        raise ValueError("Parcel IDs must be unique")

    unknown_destinations = sorted({p.destination for p in parcels if p.destination not in graph})
    if unknown_destinations:
        raise ValueError(f"Parcel destination(s) missing from graph: {', '.join(unknown_destinations)}")

    prioritized = merge_sort_parcels(parcels)
    packing = solve_knapsack(prioritized, capacity_kg)
    selected_ids = {parcel.parcel_id for parcel in packing.selected_parcels}
    rejected = tuple(parcel for parcel in prioritized if parcel.parcel_id not in selected_ids)
    delivery_nodes = {parcel.destination for parcel in packing.selected_parcels}
    route = nearest_neighbor_tsp(graph, depot, delivery_nodes, return_to_depot=True)

    return DeliveryPlan(
        sorted_parcels=tuple(prioritized),
        packing=packing,
        rejected_parcels=rejected,
        route=route,
    )


def plan_to_dict(plan: DeliveryPlan) -> dict[str, object]:
    """Convert the complete plan into a JSON-serializable dictionary."""
    return {
        "sorted_parcels": [parcel.to_dict() for parcel in plan.sorted_parcels],
        "selected_parcels": [parcel.to_dict() for parcel in plan.packing.selected_parcels],
        "rejected_parcels": [parcel.to_dict() for parcel in plan.rejected_parcels],
        "capacity_kg": plan.packing.capacity_kg,
        "total_weight_kg": plan.packing.total_weight_kg,
        "unused_capacity_kg": round(plan.packing.unused_capacity_kg, 3),
        "total_reward_points": plan.packing.total_reward_points,
        "delivery_order": list(plan.route.delivery_order),
        "route_nodes": list(plan.route.route_nodes),
        "total_distance_km": plan.route.total_distance_km,
        "returns_to_depot": plan.route.returns_to_depot,
    }
