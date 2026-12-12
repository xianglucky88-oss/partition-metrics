from collections import Counter
from dataclasses import dataclass

from .alignment import aligned


@dataclass(frozen=True)
class Contingency:
    n: int
    cells: dict
    rows: dict
    cols: dict


def contingency(reference, candidate):
    left, right = aligned(reference, candidate)
    return Contingency(len(left), dict(Counter(zip(left, right))), dict(Counter(left)), dict(Counter(right)))
