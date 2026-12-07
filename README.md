**# tsp-astar-house-tour
A* search with an MST heuristic to find the shortest open route visiting all 5 residences, a TSP variant in Python
**# House-Visiting Tour with A* Search (MST Heuristic)

A Python implementation of **A\* search** that plans the shortest open route starting at Sunway University and visiting every group member's residence at least once. Built as a **group project** for *CSC3206 Artificial Intelligence – Assignment 2* at Sunway University.

**Result:** the optimal tour is **10.65 km**, found after expanding only **6 states**.

```
Sunway University → Nadayu28 → The Grand Subang SS13 → Sunway Waterfront → Sunway Geo Residence → YOLO Signature
```

## The problem

- Start at **Sunway University** and visit all 5 residences: Nadayu28, The Grand Subang SS13, YOLO Signature, Sunway Waterfront, Sunway Geo Residence.
- Minimise total road distance (km), using real distances measured on Google Maps.
- The tour is an **open path**: it does not need to return to the start (this is a TSP variant, not a closed cycle).
- Roads are bidirectional, costs are constant (no traffic), and one shared vehicle makes the whole trip.

## How it works

| Component | Design |
|---|---|
| **State** | `(current_location, frozenset(visited))`. The visited set matters because arriving at the same place with a different history leaves different locations to visit. `frozenset` makes the state hashable for the explored set. |
| **Transition** | Move along an edge to a neighbouring location, adding it to the visited set. |
| **Path cost g(n)** | Cumulative distance travelled so far. |
| **Heuristic h(n)** | `MST(unvisited) + min edge from current to an unvisited node`. This is a lower bound on the remaining distance, so it is **admissible** and A\* returns an optimal route. |
| **Evaluation** | `f(n) = g(n) + h(n)`. The frontier node with the lowest `f` is expanded first. |
| **Goal test** | All locations have been visited. |
| **Duplicates** | If a state is already in the frontier, the cheaper path is kept. Explored states are skipped. |
| **Solution** | Parent pointers are followed back from the goal to rebuild the route. |

## Run it

Requires Python 3.7+ and no external packages.

```bash
python tsp_astar.py
```

### Example output

```
Expanding Sunway University            | g=0.00 h=10.25 f=10.25 | frontier=0 explored=1
Expanding Nadayu28                     | g=0.55 h=10.10 f=10.65 | frontier=4 explored=2
Expanding The Grand Subang SS13        | g=2.45 h=8.20 f=10.65 | frontier=8 explored=3
Expanding Sunway Waterfront            | g=4.95 h=5.70 f=10.65 | frontier=12 explored=4
Expanding Sunway Geo Residence         | g=6.95 h=3.70 f=10.65 | frontier=16 explored=5
Expanding YOLO Signature               | g=10.65 h=0.00 f=10.65 | frontier=20 explored=6

Route breakdown:
  Step 1: Sunway University            -> Nadayu28                      0.55 km
  Step 2: Nadayu28                     -> The Grand Subang SS13         1.90 km
  Step 3: The Grand Subang SS13        -> Sunway Waterfront             2.50 km
  Step 4: Sunway Waterfront            -> Sunway Geo Residence          2.00 km
  Step 5: Sunway Geo Residence         -> YOLO Signature                3.70 km
Total distance  : 10.65 km
Unique nodes visited : 6 / 6  (OK)
States expanded      : 6
```

Note that `f` stays at 10.65 throughout. The heuristic is so tight on this graph that A\* walks almost straight to the goal.

## Verification

- Total distance re-added by hand: 0.55 + 1.90 + 2.50 + 2.00 + 3.70 = 10.65 km.
- Brute force over all **120** visiting orders of the five residences confirmed no shorter route exists.
- Uniform Cost Search found the same route but expanded more states than A\*.
- The runner-up route (via Waterfront → YOLO → Geo Residence) is 11.60 km, 8.9% longer.

## Adapting it

- **Different start:** change `start_location` at the bottom of the script.
- **Add or remove places:** edit the `state_space` edge list (`[from, to, km]`). Names must match exactly, and the graph must allow every node to be visited.
- **Minimise travel time instead:** replace the km values with travel times; the algorithm and heuristic are unit-agnostic.

## Limitations

- Results depend on the supplied distance matrix and need a re-run if distances change.
- Assumes a complete graph with positive distances; road networks that force passing through a node twice are not modelled.
- Ignores traffic, tolls and road restrictions.
- The frontier is a sorted list, which is fine for 6 nodes but would need a priority queue (`heapq`) to scale.
