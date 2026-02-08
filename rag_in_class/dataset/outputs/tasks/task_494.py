def binary_to_integer(test_tup):
    """Convert a tuple of binary digits to an integer.

    Args:
        test_tup: A tuple of binary digits (0s and 1s).

    Returns:
        A string representation of the integer value of the binary tuple.
    """
    binary_str = "".join(str(ele) for ele in test_tup)
    return str(int(binary_str, 2))
