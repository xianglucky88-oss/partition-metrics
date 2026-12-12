"""Public sparse consensus API with merge and pair-level evidence."""
from collections.abc import Hashable, Mapping
from dataclasses import dataclass
from fractions import Fraction

from .complete_link import ConsensusMerge, cluster
from .pair_evidence import PairEvidence, sparse_votes


@dataclass(frozen=True, slots=True)
class EvidenceConsensus:
    samples: tuple[Hashable, ...]
    groups: tuple[tuple[Hashable, ...], ...]
    pair_evidence: Mapping[tuple[int, int], PairEvidence]
    merges: tuple[ConsensusMerge, ...]


def evidence_consensus(partitions, *, minimum='0.5', min_runs=1, max_pairs=1_000_000):
    """Cluster by the least-supported cross-pair, with no edge for missing evidence."""
    minimum = Fraction(str(minimum))
    if not 0 <= minimum <= 1:
        raise ValueError('minimum coherence must be in [0, 1]')
    if type(min_runs) is not int or min_runs < 1:
        raise ValueError('min_runs must be a positive integer')
    names, evidence = sparse_votes(partitions, max_pairs)
    indices, merges = cluster(len(names), evidence, minimum, min_runs)
    groups = tuple(tuple(names[i] for i in group) for group in indices)
    return EvidenceConsensus(names, groups, evidence, merges)
