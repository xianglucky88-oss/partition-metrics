from fractions import Fraction

from .contingency import contingency


def bcubed(reference, candidate):
    table = contingency(reference, candidate)
    p = sum(Fraction(c * c, table.cols[b] * table.n) for (a, b), c in table.cells.items())
    r = sum(Fraction(c * c, table.rows[a] * table.n) for (a, b), c in table.cells.items())
    return p, r, 2 * p * r / (p + r)
