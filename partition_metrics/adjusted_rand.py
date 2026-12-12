from fractions import Fraction

from .contingency import contingency
from .pair_counts import pairs, pair_counts


def adjusted_rand(reference, candidate):
    table = contingency(reference, candidate)
    counts = pair_counts(table)
    n = pairs(table.n)
    if n == 0:
        return 1
    together = counts.together_both
    a = together + counts.together_reference_only
    b = together + counts.together_candidate_only
    expected = Fraction(a * b, n)
    denominator = Fraction(a + b, 2) - expected
    return (together - expected) / denominator if denominator else Fraction(1)
