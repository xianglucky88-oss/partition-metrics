"""Build a deterministic hierarchy from eligible complete-link edges."""
from collections import defaultdict
from dataclasses import dataclass
from fractions import Fraction

from .link_candidates import LinkCandidates


@dataclass(frozen=True, slots=True)
class ConsensusMerge:
    left: int
    right: int
    joined: int
    support: Fraction


def cluster(size, evidence, minimum, min_runs):
    links = _eligible_links(size, evidence, minimum, min_runs)
    parents = list(range(size))
    merges = []
    while (candidate := links.pop()) is not None:
        left, right, score = candidate
        joined = len(parents)
        links.replace_pair(left, right, joined)
        parents[left] = parents[right] = joined
        parents.append(joined)
        merges.append(ConsensusMerge(left, right, joined, score))
    return _collect_groups(size, parents), tuple(merges)


def _eligible_links(size, evidence, minimum, min_runs):
    links = LinkCandidates(size)
    for (left, right), votes in evidence.items():
        if votes.observed >= min_runs:
            score = Fraction(votes.together, votes.observed)
            if score >= minimum:
                links.connect(left, right, score)
    return links


def _root(node, parents):
    while parents[node] != node:
        parents[node] = parents[parents[node]]
        node = parents[node]
    return node


def _collect_groups(size, parents):
    groups = defaultdict(list)
    for index in range(size):
        groups[_root(index, parents)].append(index)
    return tuple(tuple(group) for group in groups.values())
