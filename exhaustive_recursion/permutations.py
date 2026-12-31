def permutations(items):
    """
    Write a function, permutations, that takes in a list an argument.
    The function should return a 2D list where each sublist represents one of the possible permutations of the list.
    The sublists may be returned in any order.
    You may assume that the input list contains unique items.
    Time: O(n!)
    Space: O(n!)
    """
    if not items:
        return [[]]
    first = items[0]
    perms = permutations(items[1:])
    result = []
    for perm in perms:
        for i in range(len(perm) + 1):
            result.append(perm[:i] + [first] + perm[i:])
    return result

    # BACKTRACKING
    # ans = []
    # curr = []
    # seen = set()
    # def perm():
    #     if len(curr) == len(items):
    #         ans.append(curr[:])
    #         return
    #     for i in range(len(items)):
    #         if i in seen:
    #             continue
    #         seen.add(i)
    #         curr.append(items[i])
    #         perm()
    #         seen.remove(i)
    #         curr.pop()
    # perm()
    # return ans


if __name__ == "__main__":
    permutations(["a", "b", "c"])  # ->
    # [
    #   [ 'a', 'b', 'c' ],
    #   [ 'b', 'a', 'c' ],
    #   [ 'b', 'c', 'a' ],
    #   [ 'a', 'c', 'b' ],
    #   [ 'c', 'a', 'b' ],
    #   [ 'c', 'b', 'a' ]
    # ]
    permutations(["a", "b", "c"])  # ->
    # [
    #   [ 'a', 'b', 'c' ],
    #   [ 'b', 'a', 'c' ],
    #   [ 'b', 'c', 'a' ],
    #   [ 'a', 'c', 'b' ],
    #   [ 'c', 'a', 'b' ],
    #   [ 'c', 'b', 'a' ]
    # ]
    permutations([8, 2, 1, 4])  # ->
    # [
    #   [ 8, 2, 1, 4 ], [ 2, 8, 1, 4 ],
    #   [ 2, 1, 8, 4 ], [ 2, 1, 4, 8 ],
    #   [ 8, 1, 2, 4 ], [ 1, 8, 2, 4 ],
    #   [ 1, 2, 8, 4 ], [ 1, 2, 4, 8 ],
    #   [ 8, 1, 4, 2 ], [ 1, 8, 4, 2 ],
    #   [ 1, 4, 8, 2 ], [ 1, 4, 2, 8 ],
    #   [ 8, 2, 4, 1 ], [ 2, 8, 4, 1 ],
    #   [ 2, 4, 8, 1 ], [ 2, 4, 1, 8 ],
    #   [ 8, 4, 2, 1 ], [ 4, 8, 2, 1 ],
    #   [ 4, 2, 8, 1 ], [ 4, 2, 1, 8 ],
    #   [ 8, 4, 1, 2 ], [ 4, 8, 1, 2 ],
    #   [ 4, 1, 8, 2 ], [ 4, 1, 2, 8 ]
    # ]
    permutations([])  # ->
    # [
    #  [ ]
    # ]
