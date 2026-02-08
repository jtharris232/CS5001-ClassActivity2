def common_element(list1, list2):
    """Check if there is any common element between two lists."""
    for x in list1:
        if x in list2:
            return True
    return False
