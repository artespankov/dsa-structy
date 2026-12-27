# complexities
# Total recursive calls: O(V + E) (Time complexity. Time = how much work overall)
# Maximum simultaneous calls (stack depth):	O(V) (Space complexity. Space = how much work simultaneously)
# Visited set: O(V) (if tracking cycles)
from collections import deque


def largest_component(graph):
    """
    Write a function, largest_component, that takes in the adjacency list of an undirected graph.
    The function should return the size of the largest connected component in the graph.
    n = number of nodes
    e = number edges
    Time: O(e)
    Space: O(n)
    """
    visited = set()
    largest = 0
    for node in graph:
        largest = max(largest, explore_size(node, graph, visited))
    return largest


# def explore_size(node, graph, visited):
#     # DFS
#     if node in visited:
#         return 0
#     visited.add(node)
#     size = 1
#     for nei in graph[node]:
#         size += explore_size(nei, graph, visited)
#     return size


def explore_size(graph, node, visited):
    # BFS
    if node in visited:
        return 0
    visited.add(node)
    size = 0
    queue = deque([node])
    while queue:
        current = queue.popleft()
        size += 1
        for neighbor in graph[current]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return size


if __name__ == "__main__":
    largest_component(
        {0: [8, 1, 5], 1: [0], 5: [0, 8], 8: [0, 5], 2: [3, 4], 3: [2, 4], 4: [3, 2]}
    )  # -> 4
    largest_component(
        {1: [2], 2: [1, 8], 6: [7], 9: [8], 7: [6, 8], 8: [9, 7, 2]}
    )  # -> 6
    largest_component(
        {3: [], 4: [6], 6: [4, 5, 7, 8], 8: [6], 7: [6], 5: [6], 1: [2], 2: [1]}
    )  # -> 5
    largest_component({})  # -> 0
    largest_component(
        {0: [4, 7], 1: [], 2: [], 3: [6], 4: [0], 6: [3], 7: [0], 8: []}
    )  # -> 3
    largest_component({3: []})  # -> 1
