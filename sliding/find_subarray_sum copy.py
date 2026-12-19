def longest_subarray_sum(nums, target_sum):
    """
    Write a function that takes in a list and a target sum. The function should return the start and end indices (inclusive) of a subarray that sums to the target.
    You can assume that the elements of the list are nonnegative.
    Time: O(n)
    Space: O(1)
    """
    start = 0
    window_sum = 0
    longest = -1
    for end in range(0, len(nums)):
        window_sum += nums[end]
        while window_sum > target_sum:
        window_sum -= nums[start]
        start += 1
        if window_sum == target_sum:
        longest = max(end - start + 1, longest)
    return longest



if __name__ == "__main__":
    longest_subarray_sum([1, 2, 1, 5, 2, 3, 10, 1, 9, 4, 3, 3, 7], 10)  # -> 4
    # the longest subarray with a sum of 10 is [2, 1, 5, 2] and its length is 4
    longest_subarray_sum([1, 2, 1, 5, 2, 3, 10, 1, 9, 4, 3, 3, 7], 10)  # -> 4
    # the longest subarray with a sum of 10 is [2, 1, 5, 2] and its length is 4
    longest_subarray_sum([4, 2, 2, 2, 1, 1], 6)  # -> 4
    longest_subarray_sum([1, 5, 2, 4, 9, 2], 11)  # -> 3
    longest_subarray_sum([10, 4, 8, 4], 8)  # -> 1
    longest_subarray_sum([10, 4, 8, 0, 4], 8)  # -> 2
    longest_subarray_sum([2, 4, 1, 1, 2], 10)  # -> 5
