state_space = [
    # Sunway University
    ["Sunway University", "Nadayu28", 0.55],
    ["Sunway University", "The Grand Subang SS13", 1.9],
    ["Sunway University", "YOLO Signature", 3.8],
    ["Sunway University", "Sunway Waterfront", 1.6],
    ["Sunway University", "Sunway Geo Residence", 2.7],

    # Nadayu28
    ["Nadayu28", "Sunway University", 0.55],
    ["Nadayu28", "The Grand Subang SS13", 1.9],
    ["Nadayu28", "YOLO Signature", 4.6],
    ["Nadayu28", "Sunway Waterfront", 2.1],
    ["Nadayu28", "Sunway Geo Residence", 3.4],

    # The Grand Subang SS13
    ["The Grand Subang SS13", "Sunway University", 1.9],
    ["The Grand Subang SS13", "Nadayu28", 1.9],
    ["The Grand Subang SS13", "YOLO Signature", 4.2],
    ["The Grand Subang SS13", "Sunway Waterfront", 2.5],
    ["The Grand Subang SS13", "Sunway Geo Residence", 3.5],

    # YOLO Signature
    ["YOLO Signature", "Sunway University", 3.8],
    ["YOLO Signature", "Nadayu28", 4.6],
    ["YOLO Signature", "The Grand Subang SS13", 4.2],
    ["YOLO Signature", "Sunway Waterfront", 5.6],
    ["YOLO Signature", "Sunway Geo Residence", 3.7],

    # Sunway Waterfront
    ["Sunway Waterfront", "Sunway University", 1.6],
    ["Sunway Waterfront", "Nadayu28", 2.1],
    ["Sunway Waterfront", "The Grand Subang SS13", 2.5],
    ["Sunway Waterfront", "YOLO Signature", 5.6],
    ["Sunway Waterfront", "Sunway Geo Residence", 2.0],

    # Sunway Geo Residence
    ["Sunway Geo Residence", "Sunway University", 2.7],
    ["Sunway Geo Residence", "Nadayu28", 3.4],
    ["Sunway Geo Residence", "The Grand Subang SS13", 3.5],
    ["Sunway Geo Residence", "YOLO Signature", 3.7],
    ["Sunway Geo Residence", "Sunway Waterfront", 2.0]
]

graph = {}
nodes = set()
for u, v, w in state_space:
    graph.setdefault(u, {})[v] = w
    nodes.add(u)
    nodes.add(v)

nodes = list(nodes)
num_nodes = len(nodes)

def mst_cost(unvisited_nodes):
    if len(unvisited_nodes) <= 1:
        return 0.0

    node_set = set(unvisited_nodes)
    start_node = unvisited_nodes[0]
    visited = {start_node}
    edges = []

    for neighbor, weight in graph[start_node].items():
        if neighbor in node_set:
            edges.append((weight, start_node, neighbor))

    cost = 0.0
    while edges and len(visited) < len(unvisited_nodes):
        edges.sort(key=lambda e: e[0])
        weight, u, v = edges.pop(0)
        if v in visited:
            continue

        visited.add(v)
        cost += weight
        for neighbor, w in graph[v].items():
            if neighbor not in node_set or neighbor in visited:
                continue
            edges.append((w, v, neighbor))
    return cost

def heuristic(current_node, visited_nodes):
    unvisited = [n for n in nodes if n not in visited_nodes]
    if not unvisited:
        return 0.0

    h_mst = mst_cost(unvisited)
    min_edge_to_unvisited = min(graph[current_node][n] for n in unvisited)

    return h_mst + min_edge_to_unvisited

class Node:
    def __init__(self, state, parent, path_cost, visited, f_score):
        self.state     = state
        self.parent    = parent
        self.path_cost = path_cost
        self.visited   = visited
        self.f_score   = f_score

def expand_node(node):
    children = []
    for neighbor, weight in graph[node.state].items():
        new_visited = set(node.visited)
        new_visited.add(neighbor)
        new_g = node.path_cost + weight

        unvisited = [n for n in nodes if n not in new_visited]
        if unvisited:
            h = heuristic(neighbor, new_visited)
        else:
            h = 0.0

        new_f = new_g + h
        children.append(Node(neighbor, node, new_g, new_visited, new_f))
    return children

def a_star_tsp_path(initial_state, trace=True):
    if initial_state not in graph:
        raise ValueError(f"Initial state '{initial_state}' not found in graph. "
                         f"Valid nodes: {sorted(graph.keys())}")

    frontier = []
    explored = set()
    expansion_count = 0

    initial_visited = {initial_state}
    h_start = heuristic(initial_state, initial_visited)
    frontier.append(Node(initial_state, None, 0, initial_visited, h_start))

    while frontier:
        frontier.sort(key=lambda n: n.f_score)
        node = frontier.pop(0)

        state_id = (node.state, frozenset(node.visited))
        if state_id in explored:
            continue
        explored.add(state_id)
        expansion_count += 1

        h_val = node.f_score - node.path_cost
        if trace:
            print(f"Expanding {node.state:<28} | g={node.path_cost:.2f} "
                  f"h={h_val:.2f} f={node.f_score:.2f} | "
                  f"frontier={len(frontier)} explored={len(explored)}")

        if len(node.visited) == num_nodes:
            solution = [node.state]
            trace_node = node
            while trace_node.parent is not None:
                solution.insert(0, trace_node.parent.state)
                trace_node = trace_node.parent
            return solution, node.path_cost, expansion_count

        children = expand_node(node)
        for child in children:
            child_id = (child.state, frozenset(child.visited))
            if child_id in explored:
                continue

            in_frontier = False
            for idx, f_node in enumerate(frontier):
                if child_id == (f_node.state, frozenset(f_node.visited)):
                    in_frontier = True
                    if child.f_score < f_node.f_score:
                        frontier[idx] = child
                    break

            if not in_frontier:
                frontier.append(child)

    return None, None, expansion_count


start_location = "Sunway University"
optimal_path, total_distance, expansions = a_star_tsp_path(start_location, trace=True)

# Output
print()
print(f"Start location  : {start_location}")
print(f"Nodes to visit  : {num_nodes}")
print("-" * 70)

if optimal_path is None:
    print(f"No valid tour found from {start_location}")
    print(f"States expanded : {expansions}")
    print("=" * 70)
else:
    print("Route breakdown:")
    for i in range(len(optimal_path) - 1):
        a, b = optimal_path[i], optimal_path[i + 1]
        revisit_label = " (revisit)" if optimal_path[:i + 1].count(b) >= 1 else ""
        print(f"  Step {i+1}: {a:<28} -> {b:<28}  {graph[a][b]:.2f} km{revisit_label}")
    print("-" * 70)
    print("Full path:")
    print(" → ".join(optimal_path))
    print(f"Total distance  : {round(total_distance, 2)} km")
    print("-" * 70)

    unique_visited = set(optimal_path)
    all_visited = unique_visited == set(nodes)

    print(f"Unique nodes visited : {len(unique_visited)} / {num_nodes}  "
          f"({'OK' if all_visited else 'INCOMPLETE'})")
    print(f"Revisits made        : {len(optimal_path) - len(unique_visited)}")
    print(f"States expanded      : {expansions}")
