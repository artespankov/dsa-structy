def longest_two_char_substring(s):
    """
    Write a function that takes in a string as an argument.
    The function should return the length of the longest substring that consists of 2 distinct characters
    Time: O(n)
    Space: O(1)
    """
    w = {}
    l = 0
    ans = 0
    for r in range(len(s)):
        w[s[r]] = w.get(s[r], 0) + 1
        while len(w) > 2:
            w[s[l]] -= 1
            if w[s[l]] == 0:
                del w[s[l]]
            l += 1
        if len(w) == 2 and r - l + 1 > ans:
            ans = r - l + 1
    return ans


if __name__ == "__main__":
    longest_two_char_substring("xyzyyx")  # -> 4
    # 'yzyy' is the longest substring of 2 distinct characters and its length is 4
    longest_two_char_substring("qrss")  # -> 3
    longest_two_char_substring("ababba")  # -> 6
    longest_two_char_substring("ttttttt")  # -> 0
    longest_two_char_substring("abacbbcbxadd")  # -> 5
