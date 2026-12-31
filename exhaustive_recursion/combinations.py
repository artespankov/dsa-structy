def create_combinations(items, k):
    """
    Write a function, create_combinations, that takes in a list and a length as arguments.
    The function should return a 2D list representing all of the combinations of the specified length.
    The items within the combinations and the combinations themselves may be returned in any order.
    You may assume that the input list contains unique elements and 1 <= k <= len(items).
    Time: O(2^n)
    Space: O(n)
    """

    if len(items) < k:
        return []
    if k == 0:
        return [[]]
    combs_with_first = []
    for combo in create_combinations(items[1:], k - 1):
        combs_with_first.append([items[0], *combo])
    combs_without_first = create_combinations(items[1:], k)
    return combs_with_first + combs_without_first

    # BACKTRACKING
    # curr = []
    # ans = []

    # def comb(i):
    #     if len(curr) == k:
    #         ans.append(curr[:])
    #         return
    #     for j in range(i + 1, len(items)):
    #         curr.append(items[j])
    #         comb(j)
    #         curr.pop()

    # for i in range(len(items)):
    #     curr.append(items[i])
    #     comb(i)
    #     curr.pop()
    # return ans


if __name__ == "__main__":
    create_combinations(["a", "b", "c"], 2)  # ->
    # [
    #   [ 'a', 'b' ],
    #   [ 'a', 'c' ],
    #   [ 'b', 'c' ]
    # ]
    create_combinations(["q", "r", "s", "t"], 2)  # ->
    # [
    #   [ 'q', 'r' ],
    #   [ 'q', 's' ],
    #   [ 'q', 't' ],
    #   [ 'r', 's' ],
    #   [ 'r', 't' ],
    #   [ 's', 't' ]
    # ]
    create_combinations(["q", "r", "s", "t"], 3)  # ->
    # [
    #   [ 'q', 'r', 's' ],
    #   [ 'q', 'r', 't' ],
    #   [ 'q', 's', 't' ],
    #   [ 'r', 's', 't' ]
    # ]
    create_combinations([1, 28, 94], 3)  # ->
    # [
    #   [ 1, 28, 94 ]
    # ]
