# complexities
# Total recursive calls: O(V + E) (Time complexity. Time = how much work overall)
# Maximum simultaneous calls (stack depth):	O(V) (Space complexity. Space = how much work simultaneously)
# Visited set: O(V) (if tracking cycles)
from collections import deque


def closest_carrot(grid, starting_row, starting_col):
    """
    Write a function, has_cycle, that takes in an object representing the adjacency list of a directed graph.
    The function should return a boolean indicating whether or not the graph contains a cycle.
    r = number of rows
    c = number of columns
    Time: O(rc)
    Space: O(rc)
    """
    # shortest path = BFS !!!
    q = deque([(starting_row, starting_col, 0)])
    visited = set((starting_row, starting_col))
    while q:
        r, c, distance = q.popleft()
        if grid[r][c] == "C":
            return distance
        visited.add((r, c))
        for dr, dc in [(r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)]:
            if (
                dr < 0
                or dr >= len(grid)
                or dc < 0
                or dc >= len(grid[0])
                or (dr, dc) in visited
                or grid[dr][dc] == "X"
            ):
                continue
            q.append((dr, dc, distance + 1))
    return -1


if __name__ == "__main__":
    grid = [
        ["O", "O", "O", "O", "O"],
        ["O", "X", "O", "O", "O"],
        ["O", "X", "X", "O", "O"],
        ["O", "X", "C", "O", "O"],
        ["O", "X", "X", "O", "O"],
        ["C", "O", "O", "O", "O"],
    ]

    closest_carrot(grid, 1, 2)  # -> 4
    grid = [
        ["O", "O", "O", "O", "O"],
        ["O", "X", "O", "O", "O"],
        ["O", "X", "X", "O", "O"],
        ["O", "X", "C", "O", "O"],
        ["O", "X", "X", "O", "O"],
        ["C", "O", "O", "O", "O"],
    ]

    closest_carrot(grid, 0, 0)  # -> 5
    grid = [
        ["O", "O", "X", "X", "X"],
        ["O", "X", "X", "X", "C"],
        ["O", "X", "O", "X", "X"],
        ["O", "O", "O", "O", "O"],
        ["O", "X", "X", "X", "X"],
        ["O", "O", "O", "O", "O"],
        ["O", "O", "C", "O", "O"],
        ["O", "O", "O", "O", "O"],
    ]

    closest_carrot(grid, 3, 4)  # -> 9
    grid = [
        ["O", "O", "X", "X", "X"],
        ["O", "X", "X", "X", "C"],
        ["O", "X", "O", "X", "X"],
        ["O", "O", "O", "O", "O"],
        ["O", "X", "X", "X", "X"],
        ["O", "O", "O", "O", "O"],
        ["O", "O", "C", "O", "O"],
        ["O", "O", "O", "O", "O"],
    ]

    closest_carrot(grid, 3, 4)  # -> 9
    grid = [
        ["O", "O", "X", "O", "O"],
        ["O", "X", "X", "X", "O"],
        ["O", "X", "C", "C", "O"],
    ]

    closest_carrot(grid, 2, 0)  # -> -1
    grid = [
        ["O", "O", "O", "O", "O", "O", "O", "O", "O", "O"],
        ["O", "O", "O", "O", "O", "O", "O", "O", "O", "O"],
        ["O", "O", "O", "O", "O", "O", "O", "O", "O", "O"],
        ["O", "O", "O", "O", "O", "O", "O", "O", "O", "O"],
        ["O", "O", "O", "O", "O", "O", "O", "O", "O", "O"],
        ["O", "O", "O", "O", "O", "O", "O", "O", "O", "O"],
        ["O", "O", "O", "O", "O", "O", "O", "O", "O", "O"],
        ["O", "O", "O", "O", "O", "O", "O", "O", "O", "O"],
        ["O", "O", "O", "O", "O", "O", "O", "O", "O", "O"],
        ["O", "O", "O", "O", "O", "O", "O", "O", "O", "O"],
        ["O", "O", "O", "O", "O", "O", "O", "O", "X", "X"],
        ["O", "O", "O", "O", "O", "O", "O", "O", "X", "C"],
    ]

    closest_carrot(grid, 0, 0)  # -> -1
    grid = [
        ["O", "O", "X", "C", "O"],
        ["O", "X", "X", "X", "O"],
        ["C", "X", "O", "O", "O"],
    ]

    closest_carrot(grid, 2, 2)  # -> 5
