"""Count co-observations only for pairs that appear in a run."""
from dataclasses import dataclass
from itertools import combinations
from types import MappingProxyType


@dataclass(frozen=True, slots=True)
class PairEvidence:
    together: int
    observed: int


class PairBudgetExceeded(ValueError):
    def __init__(self, limit, run):
        self.limit = limit
        self.run = run
        super().__init__(f'pair evidence limit {limit} exceeded in partition {run}')


def sparse_votes(partitions, max_pairs):
    if type(max_pairs) is not int or max_pairs < 0:
        raise ValueError('max_pairs must be a nonnegative integer')
    order = {}
    totals = {}
    for run, partition in enumerate(partitions):
        indexed = [(order.setdefault(key, len(order)), label) for key, label in partition.items()]
        _count_run(totals, indexed, max_pairs, run)
    return tuple(order), MappingProxyType({pair: PairEvidence(*counts) for pair, counts in totals.items()})


def _count_run(totals, indexed, max_pairs, run):
    for (i, left), (j, right) in combinations(indexed, 2):
        key = (i, j) if i < j else (j, i)
        counts = totals.get(key)
        if counts is None:
            if len(totals) == max_pairs:
                raise PairBudgetExceeded(max_pairs, run)
            counts = totals[key] = [0, 0]
        if left == right:
            counts[0] += 1
        counts[1] += 1
