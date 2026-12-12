from collections import defaultdict
from fractions import Fraction

from .contingency import contingency


def purity(reference, candidate):
    table = contingency(reference, candidate)
    majority = defaultdict(int)
    for (_, name), count in table.cells.items():
        majority[name] = max(majority[name], count)
    return Fraction(sum(majority.values()), table.n)
