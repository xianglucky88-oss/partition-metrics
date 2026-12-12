from itertools import combinations


def diameters(matrix, groups):
    return {name: max((matrix[i][j] for i, j in combinations(indices, 2)), default=0.0)
            for name, indices in groups.items()}
