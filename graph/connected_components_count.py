# complexities
# Total recursive calls: O(V + E) (Time complexity. Time = how much work overall)
# Maximum simultaneous calls (stack depth):	O(V) (Space complexity. Space = how much work simultaneously)
# Visited set: O(V) (if tracking cycles)
from collections import deque


def connected_components_count(graph):
    """
    Write a function, connected_components_count, that takes in the adjacency list of an undirected graph.
    The function should return the number of connected components within the graph.
    n = number of nodes
    e = number edges
    Time: O(e)
    Space: O(n)
    """
    # union find?
    visited = set()
    # def bfs(graph, src):
    #     from collections import deque
    #     if src in visited: return False
    #     visited.add(src)
    #     queue = deque([src])
    #     while queue:
    #         current = queue.popleft()
    #         for neighbor in graph[current]:
    #             if neighbor not in visited:
    #                 visited.add(neighbor)
    #                 queue.append(neighbor)
    #     return True

    def dfs(node):
        if node in visited:
            return False
        visited.add(node)
        for nei in graph[node]:
            dfs(nei)
        return True

    count = 0
    for node in graph:
        if dfs(node):  # or bfs
            count += 1
    return count


if __name__ == "__main__":
    connected_components_count(
        {0: [8, 1, 5], 1: [0], 5: [0, 8], 8: [0, 5], 2: [3, 4], 3: [2, 4], 4: [3, 2]}
    )  # -> 2
    connected_components_count(
        {1: [2], 2: [1, 8], 6: [7], 9: [8], 7: [6, 8], 8: [9, 7, 2]}
    )  # -> 1
    connected_components_count(
        {3: [], 4: [6], 6: [4, 5, 7, 8], 8: [6], 7: [6], 5: [6], 1: [2], 2: [1]}
    )  # -> 3
    connected_components_count({})  # -> 0
    connected_components_count(
        {0: [4, 7], 1: [], 2: [], 3: [6], 4: [0], 6: [3], 7: [0], 8: []}
    )  # -> 5
