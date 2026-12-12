from itertools import combinations


def separation(matrix, groups):
    return min(matrix[i][j] for a, b in combinations(groups.values(), 2) for i in a for j in b)
