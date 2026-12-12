from .contingency import contingency
from .entropy import entropy
from .information import information


def v_measure(reference, candidate):
    table = contingency(reference, candidate)
    info = information(table)
    a = entropy(table.rows.values(), table.n)
    b = entropy(table.cols.values(), table.n)
    h = min(1.0, max(0.0, info / a)) if a else 1.0
    c = min(1.0, max(0.0, info / b)) if b else 1.0
    return h, c, 2 * h * c / (h + c) if h + c else 0.0
