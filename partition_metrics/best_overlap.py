from fractions import Fraction

from .contingency import contingency


def best_overlap(reference, candidate):
    table = contingency(reference, candidate)
    best = {name: Fraction() for name in table.rows}
    for (a, b), count in table.cells.items():
        best[a] = max(best[a], Fraction(count, table.rows[a] + table.cols[b] - count))
    return best
