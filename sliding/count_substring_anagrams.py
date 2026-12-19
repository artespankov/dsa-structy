def count_substring_anagrams(s, anagram):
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
    from collections import Counter
    ac = Counter(anagram)
    wc = Counter(s[:len(anagram)])
    count = 1 if ac == wc else 0
    for i in range(0, len(s) - len(anagram)):
        wc[s[i]] -= 1
        wc[s[i + len(anagram)]] += 1
        if wc == ac:
            count += 1
    return count


if __name__ == "__main__":
    count_substring_anagrams("tacoctacabcatt", "cat")  # -> 4
    # the 4 substrings that are an anagram of "cat" are:
    #  - tac
    #  - cta
    #  - tac
    #  - cat
    count_substring_anagrams("qtqt", "qt") # -> 3
    count_substring_anagrams("gattactat", "att") # -> 3

    count_substring_anagrams("gattactat", "tag") # -> 1
    count_substring_anagrams("rreeadreaerrand", "reade") # -> 4
    count_substring_anagrams("versorevairlg", "serve") # -> 0
