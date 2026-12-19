from collections import Counter


def has_substring_anagram(s, anagram):
    """
    Write a function that takes in a string and an anagram.
    The function should return a boolean indicating whether or not the string contains a substring
    with the same characters as the anagram.
    You can assume that the string contains no duplicate characters.
    You can assume that the anagram contains no duplicate characters.
    You can assume that the anagram is not longer than the string.
    n = length of string
    k = length of anagram
    Time: O(n*k)
    Space: O(k)
    """
    anagram_set = set(anagram)
    win_set = set(s[: len(anagram)])
    if anagram_set == win_set:
        return True
    for i in range(len(s) - len(anagram)):
        win_set.remove(s[i])
        win_set.add(s[i + len(anagram)])
        if win_set == anagram_set:
            return True
    return False

    # ac = Counter(anagram)
    # count = 0
    # sc = {}
    # L = 0
    # for R in range(len(s)):
    #     sc[s[R]] = sc.get(s[R], 0) + 1
    #     if R - L + 1 >= len(anagram):
    #         if ac == sc:
    #             count += 1
    #         sc[s[L]] -= 1
    #         if sc[s[L]] == 0:
    #             del sc[s[L]]
    #         L += 1
    # return count


if __name__ == "__main__":
    has_substring_anagram("greyhounds", "hoy")  # -> True
    # the substring "yho" is an anagram of "hoy"
    has_substring_anagram("gruyheonds", "hoy")  # -> False

    has_substring_anagram("breakdowns", "snow")  # -> True
    has_substring_anagram("dermatoglyphics", "red")  # -> True
    has_substring_anagram("southernly", "thorny")  # -> false
    has_substring_anagram("southernly", "nerlysouth")  # -> true
