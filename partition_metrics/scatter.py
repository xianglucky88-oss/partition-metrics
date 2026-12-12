from math import dist, fsum


def scatter(rows, groups, centers, grand):
    within = fsum(dist(rows[i], centers[name]) ** 2 for name, indices in groups.items() for i in indices)
    between = fsum(len(indices) * dist(centers[name], grand) ** 2 for name, indices in groups.items())
    return within, between
