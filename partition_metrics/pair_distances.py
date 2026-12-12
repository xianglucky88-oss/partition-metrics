from .metric import checked_metric


def pair_distances(rows, distance=None):
    metric = checked_metric(distance)
    size = len(rows)
    matrix = [[0.0] * size for _ in rows]
    for i in range(size):
        for j in range(i):
            matrix[i][j] = matrix[j][i] = metric(rows[i], rows[j])
    return matrix
