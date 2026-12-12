from dataclasses import dataclass


def pairs(n):
    return n * (n - 1) // 2


@dataclass(frozen=True)
class PairCounts:
    together_both: int
    together_reference_only: int
    together_candidate_only: int
    apart_both: int


def pair_counts(table):
    both = sum(map(pairs, table.cells.values()))
    ref = sum(map(pairs, table.rows.values()))
    cand = sum(map(pairs, table.cols.values()))
    return PairCounts(both, ref - both, cand - both, pairs(table.n) - ref - cand + both)
