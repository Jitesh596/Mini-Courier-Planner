"""Weighted graph, Dijkstra shortest paths, and nearest-neighbor TSP heuristic."""

import heapq
import math
from dataclasses import dataclass
from collections.abc import Iterable, Mapping

Graph = dict[str, dict[str, float]]


@dataclass(frozen=True)
class RouteResult:
    route_nodes: tuple[str, ...]
    delivery_order: tuple[str, ...]
    total_distance_km: float
    returns_to_depot: bool


def build_graph(
    nodes: Iterable[str], edges: Iterable[Mapping[str, object]]
) -> Graph:
    """Build an undirected weighted adjacency-list graph."""
    graph: Graph = {}
    for node in nodes:
        name = str(node).strip()
        if not name:
            raise ValueError("Graph node names cannot be empty")
        graph.setdefault(name, {})

    for edge in edges:
        source = str(edge["from"])
        target = str(edge["to"])
        distance = float(edge["distance_km"])
        if source not in graph or target not in graph:
            raise ValueError(f"Edge references unknown node: {source} -> {target}")
        if distance < 0 or not math.isfinite(distance):
            raise ValueError("Edge distances must be finite and non-negative")
        graph[source][target] = distance
        graph[target][source] = distance

    return graph


def dijkstra_all(graph: Mapping[str, Mapping[str, float]], start: str) -> tuple[dict[str, float], dict[str, str]]:
    """Return shortest distances and predecessor links from start.

    Uses a min-heap priority queue. Complexity is O((V + E) log V) for the
    adjacency-list representation used in this project.
    """
    if start not in graph:
        raise ValueError(f"Unknown start node: {start}")

    distances = {node: math.inf for node in graph}
    previous: dict[str, str] = {}
    distances[start] = 0.0
    priority_queue: list[tuple[float, str]] = [(0.0, start)]

    while priority_queue:
        current_distance, current_node = heapq.heappop(priority_queue)
        if current_distance > distances[current_node]:
            continue

        for neighbor, edge_weight in graph[current_node].items():
            weight = float(edge_weight)
            if weight < 0:
                raise ValueError("Dijkstra's algorithm cannot process negative edges")
            candidate_distance = current_distance + weight
            if candidate_distance < distances[neighbor]:
                distances[neighbor] = candidate_distance
                previous[neighbor] = current_node
                heapq.heappush(priority_queue, (candidate_distance, neighbor))

    return distances, previous


def reconstruct_path(previous: Mapping[str, str], start: str, goal: str) -> list[str]:
    """Reconstruct a path from Dijkstra predecessor links."""
    if start == goal:
        return [start]
    if goal not in previous:
        return []

    path = [goal]
    current = goal
    while current != start:
        parent = previous.get(current)
        if parent is None:
            return []
        path.append(parent)
        current = parent
    path.reverse()
    return path


def shortest_path(
    graph: Mapping[str, Mapping[str, float]], start: str, goal: str
) -> tuple[float, list[str]]:
    """Return (shortest distance, path); unreachable destinations return (inf, [])."""
    if goal not in graph:
        raise ValueError(f"Unknown goal node: {goal}")
    distances, previous = dijkstra_all(graph, start)
    distance = distances[goal]
    if math.isinf(distance):
        return math.inf, []
    return distance, reconstruct_path(previous, start, goal)


def nearest_neighbor_tsp(
    graph: Mapping[str, Mapping[str, float]],
    depot: str,
    delivery_nodes: Iterable[str],
    return_to_depot: bool = True,
) -> RouteResult:
    """Build a nearest-neighbor TSP-style delivery tour.

    At each step, Dijkstra is run from the current location and the closest
    unvisited delivery location is selected. The shortest path is appended to
    the route. Any required delivery node encountered along that path is
    marked visited as the courier passes it. Optionally, the route returns to
    the depot at the end. This is a heuristic, not an exact TSP solver.
    """
    if depot not in graph:
        raise ValueError(f"Unknown depot node: {depot}")

    remaining = set(delivery_nodes)
    if depot in remaining:
        remaining.remove(depot)
    unknown = remaining.difference(graph.keys())
    if unknown:
        raise ValueError(f"Unknown delivery node(s): {', '.join(sorted(unknown))}")

    route_nodes = [depot]
    delivery_order: list[str] = []
    total_distance = 0.0
    current = depot

    while remaining:
        distances, previous = dijkstra_all(graph, current)
        reachable = [
            (distances[node], node)
            for node in remaining
            if not math.isinf(distances[node])
        ]
        if not reachable:
            raise ValueError(f"Some delivery nodes are unreachable from {current}: {sorted(remaining)}")

        leg_distance, next_stop = min(reachable, key=lambda item: (item[0], item[1]))
        leg_path = reconstruct_path(previous, current, next_stop)
        if not leg_path:
            raise RuntimeError(f"Could not reconstruct route from {current} to {next_stop}")

        total_distance += leg_distance
        for node in leg_path[1:]:
            route_nodes.append(node)
            if node in remaining:
                remaining.remove(node)
                delivery_order.append(node)
        current = next_stop

    if return_to_depot and current != depot:
        return_distance, return_path = shortest_path(graph, current, depot)
        if not return_path:
            raise ValueError(f"Cannot return to depot from {current}")
        total_distance += return_distance
        route_nodes.extend(return_path[1:])

    return RouteResult(
        route_nodes=tuple(route_nodes),
        delivery_order=tuple(delivery_order),
        total_distance_km=round(total_distance, 3),
        returns_to_depot=return_to_depot,
    )
