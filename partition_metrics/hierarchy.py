from dataclasses import dataclass
from math import isfinite


@dataclass(frozen=True)
class Merge:
    left: int
    right: int
    height: float


def checked_merges(n, merges):
    active = set(range(n))
    last = 0
    for i, merge in enumerate(merges):
        if (not isfinite(merge.height) or merge.height < last or merge.left == merge.right or
                merge.left not in active or merge.right not in active):
            raise ValueError('invalid hierarchical merge sequence')
        last = merge.height
        active.difference_update((merge.left, merge.right))
        active.add(n + i)
        yield i, merge
