from .coassociation import coassociation
from .components import components


def consensus(partitions, minimum=0.5):
    if not 0 <= minimum <= 1:
        raise ValueError('association threshold is outside [0, 1]')
    names, votes = coassociation(partitions)
    return components(names, (pair for pair, confidence in votes.items()
                              if confidence is not None and confidence >= minimum))
