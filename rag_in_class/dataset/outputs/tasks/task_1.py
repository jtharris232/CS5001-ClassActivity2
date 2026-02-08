R = 3
C = 3

def min_cost(cost, m, n):
    # Initialize the total cost matrix with zeros
    total_cost = [[0 for _ in range(C)] for _ in range(R)]

    # Base case: starting cell cost
    total_cost[0][0] = cost[0][0]

    # Fill the first column (only one way to reach these cells)
    for i in range(1, m + 1):
        total_cost[i][0] = total_cost[i - 1][0] + cost[i][0]

    # Fill the first row (only one way to reach these cells)
    for j in range(1, n + 1):
        total_cost[0][j] = total_cost[0][j - 1] + cost[0][j]

    # Fill the rest of the matrix by choosing the minimum cost path
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            total_cost[i][j] = min(
                total_cost[i - 1][j - 1],  # Diagonal move
                total_cost[i - 1][j],      # Top move
                total_cost[i][j - 1]       # Left move
            ) + cost[i][j]

    return total_cost[m][n]
