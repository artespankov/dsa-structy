# complexities
# Total recursive calls: O(V + E) (Time complexity. Time = how much work overall)
# Maximum simultaneous calls (stack depth):	O(V) (Space complexity. Space = how much work simultaneously)
# Visited set: O(V) (if tracking cycles)
from collections import deque

# def island_count(grid):
#     seen = set()
#     def dfs(i, j):
#         if i < 0 or i >= len(grid) or j < 0 or j >= len(grid[0]):
#             return
#         if grid[i][j] == 'W': return
#         if (i,j) in seen: return
#         seen.add((i,j))
#         for (di, dj) in [(i+1, j), (i-1, j), (i, j+1), (i, j-1)]:
#             dfs(di, dj)
#         return
#     count = 0
#     for i in range(len(grid)):
#         for j in range(len(grid[0])):
#             if grid[i][j] == 'L' and (i, j) not in seen:
#                 dfs(i, j)
#                 count += 1
#     return count


def island_count(grid):
    """
    Write a function, island_count, that takes in a grid containing Ws and Ls.
    W represents water and L represents land.
    The function should return the number of islands on the grid.
    An island is a vertically or horizontally connected region of land.    r = number of rows
    c = number of columns
    Time: O(rc)
    Space: O(rc)
    """
    visited = set()
    count = 0
    for r in range(len(grid)):
        for c in range(len(grid[0])):
            if explore(grid, r, c, visited):
                count += 1
    return count


def explore(grid, r, c, visited):
    if (r, c) in visited or grid[r][c] == "W":
        return False
    visited.add((r, c))
    q = deque([(r, c)])
    while q:
        row, col = q.popleft()
        for d_row, d_col in (
            (row + 1, col),
            (row, col + 1),
            (row - 1, col),
            (row, col - 1),
        ):
            if (
                d_row < 0
                or d_row >= len(grid)
                or d_col < 0
                or d_col >= len(grid[0])
                or (d_row, d_col) in visited
                or grid[d_row][d_col] == "W"
            ):
                continue
            q.append((d_row, d_col))
            visited.add((d_row, d_col))
    return True


if __name__ == "__main__":
    grid = [
        ["W", "L", "W", "W", "W"],
        ["W", "L", "W", "W", "W"],
        ["W", "W", "W", "L", "W"],
        ["W", "W", "L", "L", "W"],
        ["L", "W", "W", "L", "L"],
        ["L", "L", "W", "W", "W"],
    ]
    island_count(grid)  # -> 3
    grid = [
        ["L", "W", "W", "L", "W"],
        ["L", "W", "W", "L", "L"],
        ["W", "L", "W", "L", "W"],
        ["W", "W", "W", "W", "W"],
        ["W", "W", "L", "L", "L"],
    ]

    island_count(grid)  # -> 4
    grid = [
        ["L", "L", "L"],
        ["L", "L", "L"],
        ["L", "L", "L"],
    ]

    island_count(grid)  # -> 1
    grid = [
        ["W", "W"],
        ["W", "W"],
        ["W", "W"],
    ]

    island_count(grid)  # -> 0
