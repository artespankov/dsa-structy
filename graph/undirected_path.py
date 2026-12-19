def undirected_path(edges, node_A, node_B):
    """
    Write a function, undirected_path, that takes in a list of edges for an undirected graph
    and two nodes (node_A, node_B).
    The function should return a boolean indicating whether or not there exists
    a path between node_A and node_B.
    You can assume that node_A and node_B both exist in the graph.
    Time: O(e)
    Space: O(e)
    """
    graph = build_graph(edges)
    return has_path(graph, node_A, node_B, set())

def build_graph(edges):
    graph = {}
    for a, b in edges:
        if a not in graph:
            graph[a] = []
        if b not in graph:
            graph[b] = []

        graph[a].append(b)
        graph[b].append(a)

        nei = graph.get(b, [])
        nei.append(a)
        graph[b] = nei
    return graph

def has_path(graph, src, dst, seen):
    if src == dst:
        return True
    if src in seen:
        return False
    seen.add(src)
    for nei in graph[src]:

        if has_path(graph, nei, dst, seen):
            return True
    return False


# bfs
from collections import deque
def has_path_bfs(graph, src, dst):
    """
    Time: O(e)
    Space: O(e)
    """
    visited = {src}
    q = deque([src])
    while q:
        n = q.popleft()
        for e in graph[n]:
            if e == dst:
                return True
            if e not in visited:
                q.append(e)
            visited.add(e)
    return False

if __name__ == "__main__":
    edges = [
        ('i', 'j'),
        ('k', 'i'),
        ('m', 'k'),
        ('k', 'l'),
        ('o', 'n')
    ]

    undirected_path(edges, 'j', 'm')  # -> True

    edges = [
      ('i', 'j'),
      ('k', 'i'),
      ('m', 'k'),
      ('k', 'l'),
      ('o', 'n')
    ]

    undirected_path(edges, 'm', 'j') # -> True

    edges = [
        ('i', 'j'),
        ('k', 'i'),
        ('m', 'k'),
        ('k', 'l'),
        ('o', 'n')
    ]

    undirected_path(edges, 'k', 'o')  # -> False

    edges = [
        ('i', 'j'),
        ('k', 'i'),
        ('m', 'k'),
        ('k', 'l'),
        ('o', 'n')
    ]

    undirected_path(edges, 'i', 'o')  # -> False

    edges = [
        ('b', 'a'),
        ('c', 'a'),
        ('b', 'c'),
        ('q', 'r'),
        ('q', 's'),
        ('q', 'u'),
        ('q', 't'),
    ]

    undirected_path(edges, 'a', 'b')  # -> True

    edges = [
        ('b', 'a'),
        ('c', 'a'),
        ('b', 'c'),
        ('q', 'r'),
        ('q', 's'),
        ('q', 'u'),
        ('q', 't'),
    ]

    undirected_path(edges, 'a', 'c')  # -> True

    edges = [
        ('b', 'a'),
        ('c', 'a'),
        ('b', 'c'),
        ('q', 'r'),
        ('q', 's'),
        ('q', 'u'),
        ('q', 't'),
    ]

    undirected_path(edges, 'r', 't')  # -> True

    edges = [
        ('b', 'a'),
        ('c', 'a'),
        ('b', 'c'),
        ('q', 'r'),
        ('q', 's'),
        ('q', 'u'),
        ('q', 't'),
    ]

    undirected_path(edges, 'r', 'b')  # -> False

    edges = [
        ('s', 'r'),
        ('t', 'q'),
        ('q', 'r'),
    ]

    undirected_path(edges, 'r', 't')  # -> True

    edges = [
        ('a', 'c'),
        ('c', 'd')
    ]

    undirected_path(edges, 'b', 'b')  # -> True

