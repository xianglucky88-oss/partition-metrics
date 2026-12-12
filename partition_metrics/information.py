from math import fsum, log2


def information(table):
    return fsum(count / table.n * log2(count * table.n / (table.rows[a] * table.cols[b]))
                for (a, b), count in table.cells.items())
