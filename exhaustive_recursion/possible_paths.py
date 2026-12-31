def possible_paths(graph, src, dst):
    """
    Write a function that takes in a graph adjacency list, a source node, and a destination node.
    The function should return a list containing all possible paths that travel between the source and destination.
    You can assume that the graph is a DAG (directed-acyclic-graph).
    n = number of nodes
    Time: O(n*2^n)
    Space: O(n*2^n)

    2^(n-2), source and dest are fixed, nodes in between of path can vary. also base of 2 - stop/not stop at node
    """
    paths = traverse(graph, src, dst)
    return [p[::-1] for p in paths]


def traverse(graph, src, dst):
    if src == dst:
        return [[dst]]
    paths = []
    for nei in graph[src]:
        neighbor_paths = traverse(graph, nei, dst)
        for path in neighbor_paths:
            path.append(src)
            paths.append(path)
    return paths

    # BACKTRACKING
    # ans = []
    # curr_path = []
    # def dfs(node):
    #     if node == dst:
    #         ans.append(curr_path[:] + [node])
    #         return
    #     curr_path.append(node)
    #     for nei in graph.get(node, []):
    #         dfs(nei)
    #     curr_path.pop()
    # dfs(src)
    # return ans


if __name__ == "__main__":
    graph = {"a": ["b", "c", "d"], "b": ["d"], "c": ["d"], "d": []}
    possible_paths(graph, "a", "d")  # ->
    # [
    #   ["a", "b", "d"],
    #   ["a", "c", "d"],
    #   ["a", "d"]
    # ]
    graph = {"a": ["b", "c", "d"], "b": ["d"], "c": ["d"], "d": []}
    possible_paths(graph, "c", "b")  # ->
    # []
    graph = {
        "a": ["b", "d"],
        "b": ["c", "e"],
        "c": ["e"],
        "d": ["b", "f"],
        "e": ["f"],
        "f": [],
    }
    possible_paths(graph, "a", "c")  # ->
    # [
    #   ["a", "b", "c"],
    #   ["a", "d", "b", "c"]
    # ]
    graph = {
        "a": ["b", "d"],
        "b": ["c", "e"],
        "c": ["e"],
        "d": ["b", "f"],
        "e": ["f"],
        "f": [],
    }
    possible_paths(graph, "a", "f")  # ->
    # [
    #   ["a", "b", "c", "e", "f"],
    #   ["a", "b", "e", "f"],
    #   ["a", "d", "b", "c", "e", "f"],
    #   ["a", "d", "b", "e", "f"],
    #   ["a", "d", "f"]
    # ]
