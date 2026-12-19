def find_subarray_sum(nums, target_sum):
    """
    Write a function that takes in a list and a target sum. The function should return the start and end indices (inclusive) of a subarray that sums to the target.
    You can assume that the elements of the list are nonnegative.
    Time: O(n)
    Space: O(1)
    """
    summ = 0
    n = len(nums)
    L = 0
    for R in range(n):
        summ += nums[R]
        while summ > target_sum:
            summ -= nums[L]
            L += 1
        if summ == target_sum:
            return L, R


if __name__ == "__main__":
    find_subarray_sum([1, 2, 3, 7, 5], 12)  # -> (1,3)
    # the subarray that spans indices 1 to 3 is [2,3,7] and its sum is 12
    find_subarray_sum([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 15)  # -> (0,4)
    find_subarray_sum([3, 1, 4, 9, 2, 1, 7], 10)  # -> (4,6)
    find_subarray_sum([3, 1, 4, 9, 2, 1, 7], 11)  # -> (3,4)
