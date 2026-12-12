from math import inf

from .diameters import diameters
from .pair_distances import pair_distances
from .partition import memberships
from .separation import separation
from .vectors import vectors


def dunn_index(points, labels, distance=None):
    rows, labels = vectors(points, labels)
    groups = memberships(labels)
    if len(groups) < 2:
        raise ValueError('Dunn index needs at least two groups')
    matrix = pair_distances(rows, distance)
    diameter = max(diameters(matrix, groups).values())
    gap = separation(matrix, groups)
    return gap / diameter if diameter else (inf if gap else None)
