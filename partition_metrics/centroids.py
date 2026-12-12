from statistics import mean


def centroid(rows):
    return tuple(map(mean, zip(*rows)))


def centroids(rows, groups):
    return {name: centroid(rows[i] for i in indices) for name, indices in groups.items()}
