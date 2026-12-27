def count_subarray_product(nums, target_product):
    """
    Write a function that takes in an array of positive integers and a target product.
    The function should return the number of subarrays that have a total product strictly less than the target.
    Time: O(n)
    Space: O(1)
    """
    start = 0
    count = 0
    window_product = 1
    for end in range(0, len(nums)):
        window_product *= nums[end]
        while window_product >= target_product and start <= end:
            window_product /= nums[start]
            start += 1
        count += end - start + 1
    return count


if __name__ == "__main__":
    count_subarray_product([2, 4, 3, 10], 31)  # -> 8
    # the 8 subarrays that have a product less than 31 are:
    # [2]
    # [4]
    # [2, 4]
    # [3]
    # [4, 3]
    # [2, 4, 3]
    # [3, 10]
    # [10]
    count_subarray_product([1, 2, 3, 4, 5, 6], 20)  # -> 10
    count_subarray_product([2, 1, 1, 2, 3, 4, 5, 6], 8)  # -> 17
    count_subarray_product(
        [1, 2, 3, 1, 10, 1, 1, 1, 1, 2, 1, 15, 2, 1, 1, 1, 1, 1, 5, 1], 20
    )  # -> 79
    count_subarray_product([5, 10, 15], 5)  # -> 0
    count_subarray_product([3, 3, 3], 1)  # -> 0
    count_subarray_product([4], 1)  # -> 0
