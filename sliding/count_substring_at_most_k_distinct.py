def count_substring_at_most_k_distinct(s, k):
    """
    Write a function that takes in a string and a number k.
    The function should return the number of substrings that consist of at most k distinct characters.
    Time: O(n)
    Space: O(k)
    """
    # w = {}
    # l = 0
    # num_substrings = 0
    # for r in range(len(s)):
    #     w[s[r]] = w.get(s[r], 0) + 1
    #     while len(w) > k:
    #         w[s[l]] -= 1
    #         if w[s[l]] == 0:
    #             del w[s[l]]
    #         l += 1
    #     num_substrings += r - l + 1
    # return num_substrings

    from collections import Counter

    def count_substring_at_most_k_distinct(s, k):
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


if __name__ == "__main__":
    count_substring_at_most_k_distinct("gattc", 3)  # -> 14
    # there are 14 substrings that consist of at most 3 distinct chars:
    #   gatt
    #   attc
    #   gat
    #   att
    #   ttc
    #   ga
    #   at
    #   tt
    #   tc
    #   g
    #   a
    #   t
    #   t
    #   c
    count_substring_at_most_k_distinct("gattc", 2)  # -> 11
    count_substring_at_most_k_distinct("abacd", 3)  # -> 13
    count_substring_at_most_k_distinct("abacd", 2)  # -> 10
    count_substring_at_most_k_distinct("racetracks", 4)  # -> 34
    count_substring_at_most_k_distinct("racetracks", 3)  # -> 27
    count_substring_at_most_k_distinct("racetracks", 2)  # -> 19
    count_substring_at_most_k_distinct("ab", 1)  # -> 2
    count_substring_at_most_k_distinct("ab", 2)  # -> 3
