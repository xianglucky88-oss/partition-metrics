from math import inf

from .centroids import centroid, centroids
from .partition import memberships
from .scatter import scatter
from .vectors import vectors


def calinski_harabasz(points, labels):
    rows, labels = vectors(points, labels)
    groups = memberships(labels)
    n, k = len(rows), len(groups)
    if not 1 < k < n:
        raise ValueError('need more than one cluster and more samples than clusters')
    within, between = scatter(rows, groups, centroids(rows, groups), centroid(rows))
    if within == 0:
        return inf if between else None
    return (between / (k - 1)) / (within / (n - k))
