from math import fsum

from .metric import checked_metric
from .partition import memberships
from .vectors import vectors


def medoids(points, labels, distance=None):
    rows, labels = vectors(points, labels)
    groups = memberships(labels)
    metric = checked_metric(distance)
    return {name: min(indices, key=lambda i: fsum(metric(rows[i], rows[j]) for j in indices if i != j))
            for name, indices in groups.items()}
