# complexities
# Total recursive calls: O(V + E) (Time complexity. Time = how much work overall)
# Maximum simultaneous calls (stack depth):	O(V) (Space complexity. Space = how much work simultaneously)
# Visited set: O(V) (if tracking cycles)
from collections import deque


def minimum_island(grid):
    """
    Write a function, minimum_island, that takes in a grid containing Ws and Ls.
    W represents water and L represents land. The function should return the size of the smallest island.
    An island is a vertically or horizontally connected region of land.
    You may assume that the grid contains at least one island.    r = number of rows
    c = number of columns
    Time: O(rc)
    Space: O(rc)
    """
    m, n = len(grid), len(grid[0])

    def explore_size(i, j):
        # DFS
        if i < 0 or i >= m or j < 0 or j >= n:
            return 0
        if grid[i][j] == "W":
            return 0
        grid[i][j] = "W"
        size = 1
        for di, dj in [(i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)]:
            size += explore_size(di, dj)
        return size

    min_size = float("inf")
    for r in range(len(grid)):
        for c in range(len(grid[0])):
            if grid[r][c] == "L":
                min_size = min(min_size, explore_size(r, c))
    return min_size if min_size < float("inf") else -1

    # BFS
    # from collections import deque
    # def minimum_island(grid):
    #     visited = set()
    #     min_size = float('inf')
    #     for r in range(len(grid)):
    #         for c in range(len(grid[0])):
    #             size = explore(grid, r, c, visited)
    #             if size > 0 and size < min_size:
    #                 min_size = size
    #     return min_size
    # def explore(grid, r, c, visited):
    #     if (r,c) in visited or grid[r][c] == "W":
    #         return 0
    #     visited.add((r,c))
    #     q = deque([(r, c)])
    #     size = 0
    #     while q:
    #         row, col = q.popleft()
    #         size += 1
    #         for d_row, d_col in [
    #             (row+1, col),
    #             (row-1, col),
    #             (row, col+1),
    #             (row, col-1)
    #         ]:
    #             if (d_row, d_col) not in visited and d_row >= 0 and d_row < len(grid) and d_col >= 0 and d_col < len(grid[0]) and grid[d_row][d_col] == "L":
    #                 q.append((d_row, d_col))
    #                 visited.add((d_row, d_col))
    #     return size


if __name__ == "__main__":
    grid = [
        ["W", "L", "W", "W", "W"],
        ["W", "L", "W", "W", "W"],
        ["W", "W", "W", "L", "W"],
        ["W", "W", "L", "L", "W"],
        ["L", "W", "W", "L", "L"],
        ["L", "L", "W", "W", "W"],
    ]

    minimum_island(grid)  # -> 2
    grid = [
        ["L", "W", "W", "L", "W"],
        ["L", "W", "W", "L", "L"],
        ["W", "L", "W", "L", "W"],
        ["W", "W", "W", "W", "W"],
        ["W", "W", "L", "L", "L"],
    ]

    minimum_island(grid)  # -> 1
    grid = [
        ["L", "L", "L"],
        ["L", "L", "L"],
        ["L", "L", "L"],
    ]

    minimum_island(grid)  # -> 9
    grid = [["W", "W"], ["L", "L"], ["W", "W"], ["W", "L"]]

    minimum_island(grid)  # -> 1
