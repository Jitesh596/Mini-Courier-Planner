# Algorithm Design, Pseudocode, and Complexity

## 1. Merge Sort – parcel prioritization

**Ordering rule:** priority descending, deadline ascending, reward points descending.

**Pseudocode**

```text
MERGE-SORT(items)
    if size(items) <= 1
        return items
    split items into left and right halves
    left  = MERGE-SORT(left)
    right = MERGE-SORT(right)
    return MERGE(left, right)

MERGE(left, right)
    compare the next item from each half using the parcel ordering rule
    move the earlier item into the output
    append any remaining items
    return output
```

- Best, average, and worst time: **O(n log n)**.
- Auxiliary space: **O(n)**.
- Stability: **stable**; items with equal keys preserve input order.
- Why selected: predictable performance for small and large datasets, and good suitability for an assignment requiring a clear sorting implementation.

## 2. 0/1 Knapsack – package selection

Let `dp[i][c]` be the maximum reward obtainable using the first `i` parcels and a capacity of `c` grams.

```text
KNAPSACK(parcels, capacity)
    create dp table with (n + 1) rows and (capacity + 1) columns
    for i from 1 to n
        for c from 0 to capacity
            exclude = dp[i - 1][c]
            include = 0
            if weight[i] <= c
                include = reward[i] + dp[i - 1][c - weight[i]]
            dp[i][c] = max(exclude, include)
    trace backwards through dp to recover selected parcels
    return selected parcels and dp[n][capacity]
```

- Time: **O(nW)**.
- Space: **O(nW)** because a full table is retained for reconstruction.
- `n`: number of parcels; `W`: capacity in grams.
- This is exact for the 0/1 Knapsack objective and the discretized gram weights used by the program.
- The objective is total `reward_points`; priority sorting is a separate preparation step.

## 3. Dijkstra – shortest individual paths

Dijkstra uses a min-heap. It starts with distance zero at the source and infinity at other nodes. It repeatedly removes the node with the smallest tentative distance and relaxes its outgoing edges.

- Time with an adjacency list and binary heap: **O((V + E) log V)**.
- Space: **O(V + E)** including the graph and distance/predecessor structures.
- Limitation: edge weights must be non-negative. The application validates this condition.

## 4. Nearest Neighbor TSP approximation – overall route

```text
NEAREST-NEIGHBOR(depot, delivery locations)
    current = depot
    remaining = set of selected delivery locations
    route = [depot]
    while remaining is not empty
        run Dijkstra from current
        choose the reachable remaining location with minimum distance
        reconstruct and append its shortest path
        mark any remaining delivery locations encountered on that path visited
        current = chosen location
    run Dijkstra from current to depot
    append return path
    return route and total distance
```

- There are at most `k` route-selection iterations.
- Each iteration runs Dijkstra once; the stated upper-bound runtime is **O(k(V + E) log V)**.
- The route heuristic is easy to trace and works on the supplied weighted graph, but it is not an exact TSP algorithm and does not guarantee the globally shortest tour.

## 5. Integrated workflow

Merge Sort prepares the parcel priority order. Knapsack selects the one-trip parcel set. The selected parcels determine the unique delivery nodes. Dijkstra provides the shortest path from the current node to candidate stops, and Nearest Neighbor selects the next stop. The route is then returned to the depot and its distance is reported.

## 6. Performance interpretation

The benchmark program uses deterministic synthetic datasets and records the median of repeated measurements. Runtime depends on the machine, Python version, graph density, and selected input sizes. Compare growth trends rather than treating the included seconds as universal performance guarantees.
