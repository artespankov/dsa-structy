def longest_unique_substring(s):
    """
    Write a function that takes in an list and a target sum. The function should return the length of the longest subarray that sums to the target.
    You can assume that the elements of the list are nonnegative.
    If there is no subarray that sums to the target, then return -1.
    Time: O(n)
    Space: O(n)
    """
    l = 0
    w = set()
    max_len = 0
    for r in range(len(s)):
        while s[r] in w:
            w.remove(s[l])
            l += 1
        w.add(s[r])
        if len(w) > max_len:
            max_len = len(w)
    return max_len


if __name__ == "__main__":
    longest_unique_substring("abcabcqbb")  # -> 4
    # 'abcq' is the longest substring with unique characters and its length is 4
    longest_unique_substring("forgeonwards")  # -> 9
    longest_unique_substring("tmmzuxt")  # -> 5
    longest_unique_substring("racecarisgreatness")  # -> 8
    longest_unique_substring("zzzzzz")  # -> 1
    longest_unique_substring("zqzzzz")  # -> 2
