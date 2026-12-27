def reverse_some_chars(s, chars):
    """
    Write a function, reverse_some_chars, that takes in string and an list of target characters.
    The function should return the string with the order of the given characters in reverse.
    n = length of string
    m = length of chars list
    Time: O(n + m)
    Space: O(n + m)
    """
    # s_list = []
    # stack = []
    # reverse = set(chars)
    # for ch in s:
    #     if ch in reverse:
    #         stack.append(ch)
    #         s_list.append("_")
    #     else:
    #         s_list.append(ch)

    # for i, ch in enumerate(s_list):
    #     if s_list[i] == "_":
    #         s_list[i] = stack.pop()

    # return "".join(s_list)

    char_set = set(chars)
    stack = []
    for ch in s:
        if ch in char_set:
            stack.append(ch)

    result = []
    for ch in s:
        if ch in char_set:
            result.append(stack.pop())
        else:
            result.append(ch)
    return "".join(result)


if __name__ == "__main__":
    reverse_some_chars("computer", ["a", "e", "i", "o", "u"])  # -> 'cemputor'
    # 'o', 'u', and 'e' are target characters in 'computer'
    # so their relative order should be reversed to result in 'cemputor'
    reverse_some_chars("skateboard", ["a", "e", "i", "o", "u"])  # -> 'skatobeard'
    reverse_some_chars("airplane", ["m", "n", "r"])  # -> 'ainplare'
    reverse_some_chars("building", ["g", "d", "i"])  # -> 'buglidni'
