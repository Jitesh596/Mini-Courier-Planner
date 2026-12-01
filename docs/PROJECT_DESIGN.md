# Phase 1 – Courier Problem Design and Planning

## 1. Problem definition

The Mini-Courier Planner simulates a courier company that receives a set of parcels and must decide which parcels can be carried on one trip and in what order delivery locations should be visited. The courier starts at a depot. Each parcel has a destination represented by a node in a weighted road graph.

The system has two connected decisions:

1. **Packing decision:** choose a subset of parcels with the greatest total reward while staying within the courier's maximum weight capacity.
2. **Routing decision:** visit each unique destination of a selected parcel and return to the depot using short paths in the road graph.

## 2. Objectives

- Prioritize parcels by their urgency and deadline.
- Select an optimal parcel subset for a fixed weight capacity using 0/1 Knapsack DP.
- Represent delivery points and road distances as a weighted adjacency-list graph.
- Find shortest paths with Dijkstra's algorithm.
- Approximate the overall delivery tour using the nearest-neighbor TSP heuristic.
- Measure the runtime of the major algorithmic components on increasing input sizes.

## 3. Data design

### Parcel entity

| Attribute | Type | Description |
|---|---|---|
| parcel_id | string | Unique parcel ID |
| recipient | string | Simulated recipient name |
| destination | string | Destination graph node |
| weight_kg | float | Weight in kilograms |
| priority | integer | 1 (low) to 5 (urgent) |
| deadline_hours | integer | Simulated time remaining |
| reward_points | integer | Knapsack value |

### Delivery graph

- **Vertex:** depot or delivery location.
- **Edge:** direct road connection between two vertices.
- **Weight:** distance in kilometres.
- **Representation:** adjacency list, where `graph[u][v]` stores the distance from node `u` to node `v`.
- **Graph type:** undirected, weighted, and required to be connected for all selected delivery destinations.

## 4. Algorithm selection and integration

### Step A – Parcel prioritization

Merge Sort orders parcels by:

1. Priority descending (5 before 4, etc.).
2. Deadline ascending (nearer deadline first).
3. Reward points descending.

The implementation is stable, so parcels with identical keys keep their input order.

### Step B – Box filling

0/1 Knapsack maximizes total reward points without exceeding capacity. Each parcel is indivisible. Kilograms are converted to grams so the dynamic-programming capacity is an integer.

### Step C – Individual shortest paths

Dijkstra's algorithm computes minimum distance from the current node to every reachable node. A predecessor map reconstructs the actual path.

### Step D – Overall delivery route

Nearest Neighbor repeatedly selects the closest unvisited selected-delivery location, where distance is obtained from Dijkstra. The resulting shortest-path legs are joined into one route. A delivery node encountered while travelling through a leg is considered visited. The courier finally returns to the depot.

## 5. Workflow

```text
Start
  |
  v
Read parcel CSV and delivery graph JSON
  |
  v
Validate parcel fields and graph destinations
  |
  v
Merge Sort: priority -> deadline -> reward
  |
  v
0/1 Knapsack DP: maximize reward within capacity
  |
  v
Find unique destinations of selected parcels
  |
  v
Nearest Neighbor loop
  |-- Run Dijkstra from current location
  |-- Select closest unvisited delivery location
  |-- Append shortest path and mark encountered stops
  |-- Repeat until all selected destinations are visited
  |
  v
Return to depot and calculate total distance
  |
  v
Print plan and save JSON output
  |
  v
End
```

## 6. Project boundaries and assumptions

This is a prototype for algorithm demonstration. The input distances, parcel records, deadlines, and reward points are sample data. The system does not use a live map API, vehicle traffic, parcel dimensions, multiple vehicles, time windows, or real customer data. The nearest-neighbor TSP method is an approximation and is not guaranteed to find the optimal tour.
