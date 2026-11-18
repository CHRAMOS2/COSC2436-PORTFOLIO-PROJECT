"""
Lab: "Cheapest Route" -- Weighted Graphs and Dijkstra's Algorithm

Part 1: Implement Dijkstra's algorithm (dict-of-dicts weighted graph).
Part 2: Compare BFS "fewest hops" vs Dijkstra "lowest cost" on a small
        San Francisco style map (Twin Peaks -> Golden Gate Bridge).
Part 3: Break Dijkstra's algorithm on purpose with a negative-weight edge.

All graphs below are hardcoded literals -- no randomness, no file I/O --
so the autograder can check exact costs, parents, and paths.
"""

from collections import deque

INFINITY = float("inf")


# ---------------------------------------------------------------------------
# PART 1: Weighted graphs and Dijkstra's algorithm
# ---------------------------------------------------------------------------

def find_lowest_cost_node(costs, processed):
    """
    Greedy selection step: among all nodes NOT already in `processed`,
    return the node with the smallest current cost. Return None if there
    are no more unprocessed nodes with a finite cost.

    This is the step that makes Dijkstra's algorithm a GREEDY algorithm:
    at every round we commit to whichever unprocessed node currently looks
    cheapest, and we never revisit that decision.
    """
    # TODO Step 1: set lowest_cost = INFINITY and lowest_cost_node = None
    lowest_cost = INFINITY
    lowest_cost_node = None
    for node, cost in costs.items():
        if node not in processed and cost < lowest_cost:
            lowest_cost = cost
            lowest_cost_node = node
    return lowest_cost_node
    # TODO Step 2: loop over costs.items() as (node, cost)
    # TODO Step 3: if node is not in processed AND cost < lowest_cost:
    #              update lowest_cost = cost and lowest_cost_node = node
    # TODO Step 4: return lowest_cost_node
    return None  # placeholder so the file still runs


def dijkstra(graph, start, finish):
    """
    Run Dijkstra's algorithm on a weighted graph represented as a
    dict-of-dicts, e.g. graph["start"] = {"a": 6, "b": 2}.

    Returns a tuple (costs, parents):
      costs   -- dict mapping node -> cheapest known cost from `start`
      parents -- dict mapping node -> the node we reached it cheapest from
    """
    costs = {}
    parents = {}

    # TODO Step 1: initialize costs[node] = INFINITY and parents[node] = None
    costs = {}
    parents = {}

    # Step 1: Initialize all nodes with INFINITY cost and None parent
    for node in graph:
        costs[node] = INFINITY
        parents[node] = None

    # Set start node cost to 0 (or populate start's direct neighbors)
    costs[start] = 0
    for neighbor, weight in graph[start].items():
        costs[neighbor] = weight
        parents[neighbor] = start

    # Step 3: Track processed nodes
    processed = []

    # Step 4 & 5: Find lowest cost unprocessed node and update neighbors
    node = find_lowest_cost_node(costs, processed)
    while node is not None:
        cost = costs[node]
        neighbors = graph[node]
        for neighbor, weight in neighbors.items():
            new_cost = cost + weight
            if new_cost < costs[neighbor]:
                costs[neighbor] = new_cost
                parents[neighbor] = node
        processed.append(node)
        node = find_lowest_cost_node(costs, processed)

    return costs, parents
    #              for every node in graph
    # TODO Step 2: overwrite the entries for start's direct neighbors using
    #              graph[start]: costs[neighbor] = weight, parents[neighbor] = start
    # TODO Step 3: create an empty `processed` list to track finalized nodes
    # TODO Step 4: node = find_lowest_cost_node(costs, processed)
    # TODO Step 5: while node is not None:
    #                cost = costs[node]
    #                neighbors = graph[node]
    #                for each neighbor, weight in neighbors.items():
    #                    new_cost = cost + weight
    #                    if new_cost < costs[neighbor]:
    #                        costs[neighbor] = new_cost
    #                        parents[neighbor] = node
    #                processed.append(node)
    #                node = find_lowest_cost_node(costs, processed)
    #
    # TODO: Add a comment here explaining, in your own words, why the
    #       `processed` list is required -- what would go wrong (and how
    #       much extra work would happen) if a node could be reprocessed?

    return costs, parents


def build_path(parents, start, finish):
    """
    Walk the parents table backwards from `finish` to `start`, then
    reverse the result so it reads start -> ... -> finish.
    """
    path = []
    # TODO Step 1: set node = finish
    path = []
    node = finish
    while node is not None:
        path.append(node)
        node = parents.get(node)
    path.reverse()
    return path
    # TODO Step 2: while node is not None:
    #                append node to path
    #                node = parents.get(node)
    # TODO Step 3: reverse path so it goes from start to finish
    # TODO Step 4: return path
    return path


# Book's warm-up graph: Start / A / B / Finish (dict-of-dicts)
book_graph = {}
book_graph["start"] = {"a": 6, "b": 2}
book_graph["a"] = {"finish": 1}
book_graph["b"] = {"a": 3, "finish": 5}
book_graph["finish"] = {}


# ---------------------------------------------------------------------------
# PART 2: Fewest hops vs. lowest cost (Twin Peaks -> Golden Gate Bridge)
# ---------------------------------------------------------------------------

def bfs_shortest_path(graph, start, finish):
    """
    Provided from Chapter 6: breadth-first search finds the path with the
    FEWEST EDGES (hops) on an unweighted graph (dict-of-lists). This
    function is already implemented for you -- study it, don't edit it.
    """
    queue = deque([start])
    visited = set([start])
    parents = {start: None}

    while queue:
        node = queue.popleft()
        if node == finish:
            break
        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                parents[neighbor] = node
                queue.append(neighbor)

    path = []
    node = finish
    while node is not None:
        path.append(node)
        node = parents.get(node)
    path.reverse()
    return path


# Unweighted version (dict-of-lists) -- same map, ignoring travel time.
sf_unweighted = {
    "twin_peaks": ["a", "c"],
    "a": ["b"],
    "b": ["golden_gate"],
    "c": ["d"],
    "d": ["e"],
    "e": ["golden_gate"],
    "golden_gate": [],
}

# Weighted version (dict-of-dicts) -- edge weights are travel time.
# The 3-segment route (twin_peaks -> a -> b -> golden_gate) is SLOWER
# than the 4-segment route (twin_peaks -> c -> d -> e -> golden_gate).
sf_weighted = {
    "twin_peaks": {"a": 10, "c": 3},
    "a": {"b": 10},
    "b": {"golden_gate": 10},
    "c": {"d": 3},
    "d": {"e": 3},
    "e": {"golden_gate": 3},
    "golden_gate": {},
}


# ---------------------------------------------------------------------------
# PART 3: Break Dijkstra's algorithm on purpose (negative-weight edge)
# ---------------------------------------------------------------------------

# Trade graph with a negative-weight edge (a -> b costs -10).
# The TRUE cheapest route start -> a -> b -> finish costs 2 + (-10) + 5 = -3,
# but Dijkstra's algorithm will mark "b" as processed too early (via the
# direct start -> b edge, cost 1) and never reconsider it once the cheaper
# path through "a" is discovered.
negative_graph = {
    "start": {"b": 1, "a": 2},
    "a": {"b": -10, "finish": 100},
    "b": {"finish": 5},
    "finish": {},
}


def main():
    print("=== Part 1: Book's Start/A/B/Finish graph ===")
    costs, parents = dijkstra(book_graph, "start", "finish")
    print(costs)
    print(parents)
    path = build_path(parents, "start", "finish")
    print(path)

    print("=== Part 2: Twin Peaks -> Golden Gate Bridge ===")
    bfs_path = bfs_shortest_path(sf_unweighted, "twin_peaks", "golden_gate")
    print("BFS path (fewest hops):")
    print(bfs_path)

    sf_costs, sf_parents = dijkstra(sf_weighted, "twin_peaks", "golden_gate")
    dijkstra_path = build_path(sf_parents, "twin_peaks", "golden_gate")
    print("Dijkstra path (lowest cost):")
    print(dijkstra_path)
    print("Dijkstra total cost:")
    print(sf_costs.get("golden_gate"))

    # TODO: In a comment (or a print statement), explain in your own words
    #       what BFS thinks "shortest" means versus what Dijkstra thinks
    #       "shortest" means, based on the two results printed above.
    # BFS finds the path with the fewest segments/hops, completely ignoring edge weights.
    # Dijkstra finds the path with the lowest total accumulated weight, regardless of how many hops it takes.

    print("=== Part 3: Negative-weight edge breaks Dijkstra ===")
    neg_costs, neg_parents = dijkstra(negative_graph, "start", "finish")
    print(neg_costs)
    print(neg_parents)
    neg_path = build_path(neg_parents, "start", "finish")
    print(neg_path)

    # TODO: Hand-trace the algorithm on `negative_graph`. Identify which
    #       node got marked "processed" too early, and write 2-3 sentences
    #       (as a comment here) explaining the assumption that broke:
    #       once Dijkstra finalizes a node it never reconsiders it, and a
    #       negative edge means a cheaper route can still appear later.
    #       Also name the algorithm (Bellman-Ford) that handles this case.
    # Node 'b' was marked processed too early when its initial cost was 1 via start.
    # Dijkstra assumes finalized costs can never decrease because edge weights are positive, but the negative edge (a -> b: -10) created a cheaper route (-8) after 'b' was already processed.
    # Because Dijkstra never reconsiders processed nodes, it missed the true shortest path; graphs with negative edge weights require the Bellman-Ford algorithm instead.

    # TODO: Reflection -- in a comment, answer: where does the "cost" on
    #       an edge come from in real routing software (travel time,
    #       tolls, elevation, data-transfer latency, etc.), and how does
    #       changing what you measure change the answer without changing
    #       a single line of the algorithm?
    # In real routing, edge weights come from whichever physical or financial metric you choose to minimize, such as travel duration, distance, fuel usage, tolls, or network latency.
    # Changing what you measure changes the weights assigned to the edges, which directs the algorithm toward a different optimal route without altering the underlying search logic.


if __name__ == "__main__":
    main()
