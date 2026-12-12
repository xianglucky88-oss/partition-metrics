from .contingency import contingency
from .entropy import entropy
from .information import information


def variation_of_information(reference, candidate):
    table = contingency(reference, candidate)
    return max(0.0, entropy(table.rows.values(), table.n) + entropy(table.cols.values(), table.n)
               - 2 * information(table))
