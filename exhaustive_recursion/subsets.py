def subsets(elements):
    """
    Write a function, subsets, that takes in a list as an argument.
    The function should return a 2D list where each sublist represents one of the possible subsets of the list.
    The elements within the subsets and the subsets themselves may be returned in any order.
    You may assume that the input list contains unique elements.
    Time: O(2^n)
    Space: O(n)
    """
    ans = []
    curr = []

    def rec(i):
        if i >= len(elements):
            ans.append(curr[:])
            return
        rec(i + 1)  #  not take

        curr.append(elements[i])  #  take
        rec(i + 1)
        curr.pop()

    rec(0)
    return ans

    # if not elements:
    #     return [[]]
    # subsets_without_first = subsets(elements[1:])
    # subsets_with_first = []
    # for sub in subsets_without_first:
    #     subsets_with_first.append([elements[0], *sub])
    # return subsets_with_first + subsets_without_first


if __name__ == "__main__":
    subsets(["a", "b"])  # ->
    # [
    #   [],
    #   [ 'b' ],
    #   [ 'a' ],
    #   [ 'a', 'b' ]
    # ]
    subsets(["a", "b", "c"])  # ->
    # [
    #   [],
    #   [ 'c' ],
    #   [ 'b' ],
    #   [ 'b', 'c' ],
    #   [ 'a' ],
    #   [ 'a', 'c' ],
    #   [ 'a', 'b' ],
    #   [ 'a', 'b', 'c' ]
    # ]
    subsets(["x"])  # ->
    # [
    #   [],
    #   [ 'x' ]
    # ]
    subsets([])  # ->
    # [
    #   []
    # ]
    subsets(["q", "r", "s", "t"])  # ->
    # [
    #   [],
    #   [ 't' ],
    #   [ 's' ],
    #   [ 's', 't' ],
    #   [ 'r' ],
    #   [ 'r', 't' ],
    #   [ 'r', 's' ],
    #   [ 'r', 's', 't' ],
    #   [ 'q' ],
    #   [ 'q', 't' ],
    #   [ 'q', 's' ],
    #   [ 'q', 's', 't' ],
    #   [ 'q', 'r' ],
    #   [ 'q', 'r', 't' ],
    #   [ 'q', 'r', 's' ],
    #   [ 'q', 'r', 's', 't' ]
    # ]
