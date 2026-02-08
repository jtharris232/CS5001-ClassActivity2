def mul_consecutive_nums(nums):
    """Multiply each pair of consecutive numbers in the input list.

    Args:
        nums: List of numbers (int or float)

    Returns:
        List of products of consecutive pairs. For a list of length n,
        returns a list of length n-1.
    """
    return [a * b for a, b in zip(nums[:-1], nums[1:])]
