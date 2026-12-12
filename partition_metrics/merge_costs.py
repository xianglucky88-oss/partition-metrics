"""Price hierarchy nodes relative to a partition of singletons."""
from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Subtree:
    size: int
    together_delta: int
    children: tuple[int, int] | None


def _cross_delta(left, right, evidence):
    # Every cross-pair has been observed by the complete-link eligibility rule.
    # Previously every co-clustering vote disagreed. After joining, every
    # separation vote disagrees. Each such pair is visited at its LCA only.
    change = 0
    for i in left:
        for j in right:
            votes = evidence[(i, j) if i < j else (j, i)]
            change += votes.observed - 2 * votes.together
    return change


def price_forest(consensus):
    size = len(consensus.samples)
    nodes = [Subtree(1, 0, None) for _ in range(size)]
    members = {leaf: [leaf] for leaf in range(size)}
    for merge in consensus.merges:
        left = members.pop(merge.left)
        right = members.pop(merge.right)
        if len(right) > len(left):
            left, right = right, left
        delta = nodes[merge.left].together_delta + nodes[merge.right].together_delta
        delta += _cross_delta(left, right, consensus.pair_evidence)
        left.extend(right)
        members[merge.joined] = left
        nodes.append(Subtree(len(left), delta, (merge.left, merge.right)))
    base = sum(pair.together for pair in consensus.pair_evidence.values())
    return base, nodes, tuple(members)
