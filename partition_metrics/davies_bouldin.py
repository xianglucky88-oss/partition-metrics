from math import dist, inf
from statistics import mean

from .centroids import centroids
from .cluster_spread import cluster_spread
from .partition import memberships
from .vectors import vectors


def davies_bouldin(points, labels):
    rows, labels = vectors(points, labels)
    groups = memberships(labels)
    if len(groups) < 2:
        raise ValueError('Davies-Bouldin index needs at least two groups')
    centers = centroids(rows, groups)
    spreads = cluster_spread(rows, groups, centers)

    def ratio(a, b):
        distance = dist(centers[a], centers[b])
        spread = spreads[a] + spreads[b]
        return spread / distance if distance else (inf if spread else 0.0)

    return mean(max(ratio(a, b) for b in groups if a != b) for a in groups)
