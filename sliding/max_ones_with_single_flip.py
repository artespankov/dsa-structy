def max_ones_with_single_flip(s):
    """
    Write a function that takes in a string containing only '0's and '1's.
    The function should return the length of the longest consecutive streak of '1's possible
    if you are allowed to change at most one '0' into a '1'.
    Time: O(n)
    Space: O(1)
    """
    zeroes = 0
    longest = 0
    L = 0
    for R in range(len(s)):
        if s[R] == "0":
            zeroes += 1
        while zeroes > 1:
            if s[L] == "0":
                zeroes -= 1
            L += 1
        longest = max(R - L + 1, longest)
    return longest


if __name__ == "__main__":
    max_ones_with_single_flip("10110110")  # -> 5
    # flipping the second 0 will give us the longest streak of 1s
    max_ones_with_single_flip("011101101111")  # -> 7
    max_ones_with_single_flip("011101101111")  # -> 7
    max_ones_with_single_flip("01101")  # -> 4
    max_ones_with_single_flip("10110111011110111011111")  # -> 9
