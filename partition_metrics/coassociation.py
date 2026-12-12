from fractions import Fraction

from .voting import observe_partitions


def coassociation(partitions):
    names, votes = observe_partitions(tuple(partitions))
    return names, {pair: Fraction(together, observed) if observed else None
                   for pair, (together, observed) in votes.items()}
