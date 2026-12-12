from math import dist
from statistics import mean


def cluster_spread(rows, groups, centers):
    return {name: mean(dist(rows[i], centers[name]) for i in indices) for name, indices in groups.items()}
