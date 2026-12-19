# complexities
# Total recursive calls: O(V + E) (Time complexity. Time = how much work overall)
# Maximum simultaneous calls (stack depth):	O(V) (Space complexity. Space = how much work simultaneously)
# Visited set: O(V) (if tracking cycles)

def has_path(graph, src, dst):
    """
    Write a function, has_path, that takes in a dictionary representing the adjacency list
    of a directed acyclic graph and two nodes (src, dst).
    The function should return a boolean indicating whether there exists a directed path
    between the source and destination nodes.
    Time: O(v + e)
    Space: O(n)
    """

    # DFS
    if src == dst: return True
    for n in graph[src]:
        if has_path(graph, n, dst):
            return True
    return False

    # BFS
    from collections import deque
    q = deque([src])
    while q:
        node = q.popleft()
        if node == dst:
            return True
        for nei in graph[node]:
            q.append(nei)
    return False


if __name__ == "__main__":
    graph = {
        'f': ['g', 'i'],
        'g': ['h'],
        'h': [],
        'i': ['g', 'k'],
        'j': ['i'],
        'k': []
    }

    has_path(graph, 'f', 'k')  # True

    graph = {
        'f': ['g', 'i'],
        'g': ['h'],
        'h': [],
        'i': ['g', 'k'],
        'j': ['i'],
        'k': []
    }

    has_path(graph, 'f', 'j')  # False

    graph = {
        'f': ['g', 'i'],
        'g': ['h'],
        'h': [],
        'i': ['g', 'k'],
        'j': ['i'],
        'k': []
    }

    has_path(graph, 'i', 'h')  # True

    graph = {
        'v': ['x', 'w'],
        'w': [],
        'x': [],
        'y': ['z'],
        'z': [],
    }

    has_path(graph, 'v', 'w')  # True

    graph = {
        'v': ['x', 'w'],
        'w': [],
        'x': [],
        'y': ['z'],
        'z': [],
    }

    has_path(graph, 'v', 'z')  # False
