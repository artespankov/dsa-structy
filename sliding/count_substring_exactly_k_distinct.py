from collections import Counter


def count_substring_exactly_k_distinct(s, k):
    """
    Write a function that takes in a string and a number k.
    The function should return the number of substrings that consist of exactly k distinct characters.
    n = string length
    k = distinct character limit
    Time: O(n)
    Space: O(k)
    """

    # Solution #1 (need to know the trick)
    # at_most(4) =  exactly(4) + exactly(3) + exactly(2) + exactly(1)
    # at_most(3) =  exactly(3) + exactly(2) + exactly(1)
    # ---
    # at_most(4) = exactly(4) + at_most(3)
    # exactly(4) = at_most(4) - at_most(3)
    return _most_k_distinct(s, k) - _most_k_distinct(s, k - 1)


def _most_k_distinct(s, k):
    start = 0
    window_counter = Counter()
    num_substrings = 0
    for end, leading_char in enumerate(s):
        window_counter[leading_char] += 1
        while len(window_counter) > k:
            trailing_char = s[start]
            window_counter[trailing_char] -= 1
            start += 1
            if window_counter[trailing_char] == 0:
                del window_counter[trailing_char]
        num_substrings += end - start + 1
    return num_substrings


# Solution #2 (need to know the trick)


if __name__ == "__main__":
    count_substring_exactly_k_distinct("gattc", 3)  # -> 3
    # there are 3 substrings that consist of 3 distinct chars:
    #  gat
    #  gatt
    #  attc
    count_substring_exactly_k_distinct("abacd", 3)  # -> 3
    count_substring_exactly_k_distinct("racetracks", 4)  # -> 7
    count_substring_exactly_k_distinct("pqpqs", 2)  # -> 7
    count_substring_exactly_k_distinct("aabacbebebe", 3)  # -> 12
    count_substring_exactly_k_distinct("serenenethers", 4)
    # -> 17
