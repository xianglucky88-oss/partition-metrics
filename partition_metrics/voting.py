from collections import Counter
from itertools import combinations


def observe_partitions(partitions):
    names = dict.fromkeys(key for partition in partitions for key in partition)
    pairs = {(a, b): [0, 0] for a, b in combinations(names, 2)}
    for partition in partitions:
        for (a, b), votes in pairs.items():
            if a in partition and b in partition:
                votes[0] += partition[a] == partition[b]
                votes[1] += 1
    return tuple(names), {pair: tuple(votes) for pair, votes in pairs.items()}
