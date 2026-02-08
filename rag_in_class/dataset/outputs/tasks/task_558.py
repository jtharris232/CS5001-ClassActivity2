def digit_distance_nums(n1, n2):
    """Calculate the sum of the digits in the absolute difference between two numbers."""
    difference = abs(n1 - n2)
    digit_sum = sum(int(digit) for digit in str(difference))
    return digit_sum
