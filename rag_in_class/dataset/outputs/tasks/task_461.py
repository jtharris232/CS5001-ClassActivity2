def upper_ctr(string):
    upper_count = 0
    for char in string:
        if 'A' <= char <= 'Z':
            upper_count += 1
    return upper_count
