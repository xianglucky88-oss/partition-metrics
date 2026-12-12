from statistics import mean

from .pair_distances import pair_distances
from .partition import memberships
from .vectors import vectors


def silhouette(points, labels, distance=None):
    rows, labels = vectors(points, labels)
    groups = memberships(labels)
    if len(groups) < 2:
        raise ValueError('silhouette needs at least two groups')
    matrix = pair_distances(rows, distance)
    scores = []
    for i, label in enumerate(labels):
        own = groups[label]
        if len(own) == 1:
            scores.append(0.0)
            continue
        a = mean(matrix[i][j] for j in own if j != i)
        b = min(mean(matrix[i][j] for j in group) for name, group in groups.items() if name != label)
        scores.append((b - a) / max(a, b) if a or b else 0.0)
    return tuple(scores), mean(scores)
