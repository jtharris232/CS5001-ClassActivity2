def get_max_sum(n):
    if n == 0:
        return 0
    if n == 1:
        return 1

    res = [0, 1]
    for i in range(2, n + 1):
        max_val = max(i, res[i // 2] + res[i // 3] + res[i // 4] + res[i // 5])
        res.append(max_val)

    return res[n]
