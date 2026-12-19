def subarray_target_sum_size_k(nums, target, k):
    """
    Write a function that takes in a list of numbers, a target sum, and a size k as arguments.
    The function should return the number of subarrays of size k that sum to the target.
    You can assume that k is less than or equal to the length of the input list.
    Time: O(n) or n-k
    Space: O(1)
    """
    win_sum = sum(nums[:k])
    c = 1 if win_sum == target else 0
    for i in range(len(nums) - k):
        win_sum -= nums[i]
        win_sum += nums[i + k]
        if win_sum == target:
            c += 1
    return c

    # count = 0
    # summ = 0
    # L = 0
    # for R in range(len(nums)):
    #     summ += nums[R]
    #     if R - L + 1 == k:
    #         if summ == target:
    #             count += 1
    #         summ -= nums[L]
    #         L += 1
    # return count


if __name__ == "__main__":
    subarray_target_sum_size_k([2, 3, 2, 2, 3, 1, 3, 8, 5, 0, 2, 4], 7, 3)  # -> 5
    # The 5 subarrays of size 3 whose sum is 7 are:
    #   [2,3,2]
    #   [3,2,2]
    #   [2,2,3]
    #   [3,1,3]
    #   [5,0,2]
    subarray_target_sum_size_k([2, 3, 2], 7, 3)  # -> 1
    subarray_target_sum_size_k(
        [1, 2, 2, 2, 2, 4, 6, 5, 1, 2, 0, 10, -2, 7], 8, 4
    )  # -> 2
    nums = [0] * 50000
    # [0,0,0,...]
    subarray_target_sum_size_k(nums, 1, 5000)  # -> 0
