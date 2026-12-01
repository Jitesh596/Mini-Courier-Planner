# Viva Preparation – Mini-Courier Planner

## Project overview

**Q1. What is the Mini-Courier Planner?**  
It is a Python application that prioritizes parcels, selects parcels under a weight limit, and generates a delivery route across a weighted graph.

**Q2. Which algorithms are used?**  
Stable Merge Sort, 0/1 Knapsack using Dynamic Programming, Dijkstra's shortest-path algorithm, and the Nearest Neighbor TSP approximation.

**Q3. Why are these algorithms integrated?**  
Sorting orders the parcels, Knapsack selects the feasible high-value set, Dijkstra finds shortest paths, and Nearest Neighbor builds an overall route from those paths.

## Sorting

**Q4. Why did you use Merge Sort?**  
It guarantees O(n log n) time in the best, average, and worst cases and is stable. It is suitable when the input size grows.

**Q5. What is stability in sorting?**  
A stable sort preserves the original relative order of elements having equal sort keys.

**Q6. What is the sorting rule in this project?**  
Higher priority first, then smaller remaining deadline, then higher reward points.

## Dynamic Programming

**Q7. What is the 0/1 Knapsack problem?**  
Each item can either be selected once or not selected. The objective is to maximize total value without exceeding the capacity.

**Q8. What do the DP table rows and columns represent?**  
A row represents how many of the first parcels are considered. A column represents a weight capacity in grams. A cell stores the maximum reward achievable for that state.

**Q9. Why convert kilograms to grams?**  
DP capacity indexes need integers. Gram conversion supports fractional kilogram parcel weights without using floating-point table indexes.

**Q10. What is the complexity of this Knapsack implementation?**  
O(nW) time and O(nW) space, where n is parcel count and W is capacity in grams.

## Graph algorithms

**Q11. What is a graph in this project?**  
Locations are vertices, roads are edges, and each edge weight stores a distance in kilometres.

**Q12. Why use an adjacency list?**  
It stores only existing road connections, which is memory-efficient for a sparse road network.

**Q13. What does Dijkstra calculate?**  
It finds the minimum distance from a source node to every reachable node when all edge weights are non-negative.

**Q14. Why can't standard Dijkstra handle negative edge weights?**  
Its greedy choice assumes that extending a path cannot later reduce the distance through a negative edge. Negative weights break that assumption.

**Q15. What is the complexity of Dijkstra here?**  
O((V + E) log V) with an adjacency list and a binary min-heap.

## Route approximation

**Q16. What is the TSP problem?**  
The Travelling Salesperson Problem asks for a minimum-length tour that visits each required location and returns to the start.

**Q17. What does Nearest Neighbor do?**  
It repeatedly moves to the closest unvisited delivery location. In this project, Dijkstra supplies the shortest-path distance to each candidate.

**Q18. Does Nearest Neighbor always find the shortest possible tour?**  
No. It is a heuristic and can produce a route longer than the optimal TSP tour.

**Q19. Why does the route return to the depot?**  
The prototype models a courier trip that starts and ends at the depot.

## Testing and demonstration

**Q20. How do you run the project?**  
Run `python main.py` from the project root after installing the requirements.

**Q21. How do you run the unit tests?**  
Run `python -m unittest discover -s tests -v`.

**Q22. How is performance measured?**  
The benchmark runs each component multiple times on deterministic synthetic datasets and records the median time using `time.perf_counter()`.

**Q23. What is one limitation?**  
The application uses static sample distances and one vehicle. It does not model live traffic or delivery time windows, and its TSP heuristic is not guaranteed optimal.

**Q24. What improvements could be made?**  
Add real map data, traffic estimates, multiple vehicles, delivery time windows, route-improvement heuristics, and shortest-path caching.

## Viva tip

Be ready to trace one example manually: show how parcel order is produced, how a DP row changes after considering one parcel, how Dijkstra updates distances, and how the nearest-neighbor choice changes the current location.
