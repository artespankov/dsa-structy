# complexities
# Total recursive calls: O(V + E) (Time complexity. Time = how much work overall)
# Maximum simultaneous calls (stack depth):	O(V) (Space complexity. Space = how much work simultaneously)
# Visited set: O(V) (if tracking cycles)
from collections import deque


def best_bridge(grid):
    """
    Write a function, best_bridge, that takes in a grid as an argument.
    The grid contains water (W) and land (L).
    There are exactly two islands in the grid.
    An island is a vertically or horizontally connected region of land.
    Return the minimum length bridge needed to connect the two islands.
    A bridge does not need to form a straight line.
    r = number of rows
    c = number of columns
    Time: O(rc)
    Space: O(rc)
    """

    # 1. find one island
    # 2. BFS toward other island
    # 3. count distance
    # 4. first met other island - is our answer
    island_1 = set()

    def dfs(i, j):
        if i < 0 or i >= len(grid) or j < 0 or j >= len(grid[0]):
            return
        if grid[i][j] == "W" or (i, j) in island_1:
            return
        island_1.add((i, j))
        for di, dj in [(i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)]:
            dfs(di, dj)

    marked = False
    for i in range(len(grid)):
        if marked:
            break
        for j in range(len(grid[0])):
            if grid[i][j] == "L":
                dfs(i, j)
                marked = True
                break

    q = deque([(i, j, 0) for i, j in island_1])
    while q:
        i, j, distance = q.popleft()
        if grid[i][j] == "L":
            return distance - 1
        for di, dj in [(i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)]:
            if di < 0 or di >= len(grid) or dj < 0 or dj >= len(grid[0]):
                continue
            if (di, dj) in island_1:
                continue
            q.append((di, dj, distance + 1))
    return -1

    # alternatvie
    # main_island = None
    # for r in range(len(grid)):
    #     for c in range(len(grid[0])):
    #         island = traverse_island(grid, r, c, set())
    #         if len(island):
    #             main_island = island
    #             break
    # visited = set(main_island)
    # q = deque([(r, c, -1) for r,c in main_island])
    # while q:
    #     r,c,distance = q.popleft()
    #     if grid[r][c] == 'L' and (r,c) not in main_island:
    #         return distance
    #     for delta_r, delta_c in (
    #         (r+1, c),
    #         (r, c+1),
    #         (r-1, c),
    #         (r, c-1)
    #     ):
    #         if _is_inbounds(grid, delta_r, delta_c) and (delta_r, delta_c) not in visited:
    #             visited.add((delta_r, delta_c))
    #             q.append((delta_r, delta_c, distance+1))

    # def _is_inbounds(grid, r, c):
    #     row_inbounds = 0 <= r < len(grid)
    #     col_inbounds = 0 <= c < len(grid[0])
    #     return row_inbounds and col_inbounds

    # def traverse_island(grid, r, c, visited):
    #     if not _is_inbounds(grid, r, c) or grid[r][c] == 'W':
    #         return visited
    #     if (r,c) in visited:
    #         return visited
    #     visited.add((r,c))
    #     traverse_island(grid, r+1, c, visited)
    #     traverse_island(grid, r, c+1, visited)
    #     traverse_island(grid, r-1, c, visited)
    #     traverse_island(grid, r, c-1, visited)
    #     return visited


if __name__ == "__main__":
    grid = [
        ["W", "W", "W", "L", "L"],
        ["L", "L", "W", "W", "L"],
        ["L", "L", "L", "W", "L"],
        ["W", "L", "W", "W", "W"],
        ["W", "W", "W", "W", "W"],
        ["W", "W", "W", "W", "W"],
    ]
    best_bridge(grid)  # -> 1
    grid = [
        ["W", "W", "W", "W", "W"],
        ["W", "W", "W", "W", "W"],
        ["L", "L", "W", "W", "L"],
        ["W", "L", "W", "W", "L"],
        ["W", "W", "W", "L", "L"],
        ["W", "W", "W", "W", "W"],
    ]
    best_bridge(grid)  # -> 2
    grid = [
        ["W", "W", "W", "W", "W"],
        ["W", "W", "W", "L", "W"],
        ["L", "W", "W", "W", "W"],
    ]
    best_bridge(grid)  # -> 3
    grid = [
        ["W", "W", "W", "W", "W", "W", "W", "W"],
        ["W", "W", "W", "W", "W", "W", "W", "W"],
        ["W", "W", "W", "W", "W", "W", "W", "W"],
        ["W", "W", "W", "W", "W", "L", "W", "W"],
        ["W", "W", "W", "W", "L", "L", "W", "W"],
        ["W", "W", "W", "W", "L", "L", "L", "W"],
        ["W", "W", "W", "W", "W", "L", "L", "L"],
        ["L", "W", "W", "W", "W", "L", "L", "L"],
        ["L", "L", "L", "W", "W", "W", "W", "W"],
        ["W", "W", "W", "W", "W", "W", "W", "W"],
    ]
    best_bridge(grid)  # -> 3
    grid = [
        ["L", "L", "L", "L", "L", "L", "L", "L"],
        ["L", "W", "W", "W", "W", "W", "W", "L"],
        ["L", "W", "W", "W", "W", "W", "W", "L"],
        ["L", "W", "W", "W", "W", "W", "W", "L"],
        ["L", "W", "W", "W", "W", "W", "W", "L"],
        ["L", "W", "W", "W", "W", "W", "W", "L"],
        ["L", "W", "W", "L", "W", "W", "W", "L"],
        ["L", "W", "W", "W", "W", "W", "W", "L"],
        ["L", "W", "W", "W", "W", "W", "W", "L"],
        ["L", "W", "W", "W", "W", "W", "W", "L"],
        ["L", "W", "W", "W", "W", "W", "W", "L"],
        ["L", "L", "L", "L", "L", "L", "L", "L"],
    ]
    best_bridge(grid)  # -> 2
    grid = [
        ["W", "L", "W", "W", "W", "W", "W", "W"],
        ["W", "L", "W", "W", "W", "W", "W", "W"],
        ["W", "W", "W", "W", "W", "W", "W", "W"],
        ["W", "W", "W", "W", "W", "W", "W", "W"],
        ["W", "W", "W", "W", "W", "W", "W", "W"],
        ["W", "W", "W", "W", "W", "W", "L", "W"],
        ["W", "W", "W", "W", "W", "W", "L", "L"],
        ["W", "W", "W", "W", "W", "W", "W", "L"],
    ]
    best_bridge(grid)  # -> 8
