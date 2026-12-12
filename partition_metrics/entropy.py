from math import fsum, log2


def entropy(counts, n):
    return fsum(count / n * log2(n / count) for count in counts if count)
