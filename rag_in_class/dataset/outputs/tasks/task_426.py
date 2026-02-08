def filter_oddnumbers(nums):
    """Return a list of odd numbers from the input list.

    Args:
        nums: List of numbers to filter.

    Returns:
        List of odd numbers from the input list.
    """
    return [num for num in nums if num % 2 != 0]
