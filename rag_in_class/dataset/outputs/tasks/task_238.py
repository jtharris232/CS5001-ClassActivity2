def number_of_substrings(s):
    """Calculate the number of possible substrings in a given string.

    Args:
        s (str): The input string.

    Returns:
        int: The number of possible substrings, calculated as n*(n+1)/2 where n is the length of the string.
    """
    str_len = len(s)
    return int(str_len * (str_len + 1) / 2)
