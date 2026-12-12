from math import isfinite


def vectors(points, labels):
    rows = tuple(tuple(map(float, point)) for point in points)
    labels = tuple(labels)
    if not rows or len(rows) != len(labels) or not rows[0]:
        raise ValueError('every point must have a cluster label')
    if any(len(row) != len(rows[0]) or not all(map(isfinite, row)) for row in rows):
        raise ValueError('expected finite, equal-dimensional points')
    return rows, labels
