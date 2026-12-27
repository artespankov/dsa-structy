# complexities
# Total recursive calls: O(V + E) (Time complexity. Time = how much work overall)
# Maximum simultaneous calls (stack depth):	O(V) (Space complexity. Space = how much work simultaneously)
# Visited set: O(V) (if tracking cycles)
def has_cycle(graph):
    """
    Write a function, has_cycle, that takes in an object representing the adjacency list of a directed graph.
    The function should return a boolean indicating whether or not the graph contains a cycle.
    n = number of nodes
    Time: O(n^2)
    Space: O(n)
    """

    VISITED = 2
    VISITING = 1
    UNVISITED = 0
    state = {n: UNVISITED for n in graph}

    def find_cycle(source):
        if state[source] == VISITED:
            return False
        if state[source] == VISITING:
            return True

        state[source] = VISITING
        for nei in graph[source]:
            if find_cycle(nei):
                return True
        state[source] = VISITED
        return False

    for node in graph:
        if find_cycle(node):
            return True
    return False

    # white-black-grey coloring
    # visited = set()
    # for start_node in graph:
    #     if cycle_detect(graph, start_node, set(), visited):
    #         return True
    # return False

    # def cycle_detect(graph, node, visiting, visited):
    #     if node in visited:
    #         return False

    #     if node in visiting:
    #         return True

    #     visiting.add(node)

    #     for neighbor in graph[node]:
    #         if cycle_detect(graph, neighbor, visiting, visited):
    #             return True

    #     visiting.remove(node)
    #     visited.add(node)
    #     return False


if __name__ == "__main__":
    has_cycle(
        {
            "a": ["b"],
            "b": ["c"],
            "c": ["a"],
        }
    )  # -> True
    has_cycle(
        {
            "a": ["b", "c"],
            "b": ["c"],
            "c": ["d"],
            "d": [],
        }
    )  # -> False
    has_cycle(
        {
            "a": ["b", "c"],
            "b": [],
            "c": [],
            "e": ["f"],
            "f": ["e"],
        }
    )  # -> True
    has_cycle(
        {
            "q": ["r", "s"],
            "r": ["t", "u"],
            "s": [],
            "t": [],
            "u": [],
            "v": ["w"],
            "w": [],
            "x": ["w"],
        }
    )  # -> False
    has_cycle(
        {
            "a": ["b"],
            "b": ["c"],
            "c": ["a"],
            "g": [],
        }
    )  # -> True
    has_cycle(
        {
            "a": ["b"],
            "b": ["c"],
            "c": ["d"],
            "d": ["b"],
        }
    )  # -> True
    has_cycle(
        {
            "a": ["b", "c"],
            "b": ["c"],
            "c": ["d"],
            "d": [],
            "e": ["c"],
        }
    )  # -> False
    has_cycle(
        {
            "a": ["b", "c"],
            "b": ["d"],
            "c": ["d"],
            "d": [],
        }
    )  # -> False
