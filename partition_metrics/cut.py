from math import isfinite

from .hierarchy import checked_merges


def threshold_cut(size, merges, height):
    if size < 0 or not isfinite(height) or height < 0:
        raise ValueError('invalid hierarchy size or cut height')
    blocks = {i: [i] for i in range(size)}
    for i, merge in checked_merges(size, merges):
        if merge.height <= height:
            blocks[size + i] = blocks.pop(merge.left) + blocks.pop(merge.right)
    labels = [None] * size
    for indices in blocks.values():
        representative = min(indices)
        for index in indices:
            labels[index] = representative
    return tuple(labels)
