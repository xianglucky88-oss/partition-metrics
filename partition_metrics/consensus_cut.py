"""Choose a fixed number of subtrees by minimizing vote disagreement."""
from collections.abc import Hashable
from dataclasses import dataclass

from .merge_costs import price_forest


@dataclass(frozen=True, slots=True)
class ConsensusCut:
    groups: tuple[tuple[Hashable, ...], ...]
    disagreements: int
    total_votes: int


def _combine(left, right, limit):
    table = {}
    for i, (first, _) in sorted(left.items()):
        for j, (second, _) in right.items():
            count = i + j
            if count > limit:
                continue
            cost = first + second
            if count not in table or cost < table[count][0]:
                table[count] = cost, i
    return table


def _solve(nodes, roots, count, minimum):
    # A node can stay whole or distribute its quota over its two children.
    tables = []
    for node in nodes:
        table = {}
        if node.children:
            left, right = node.children
            table = _combine(tables[left], tables[right], count)
        if node.size >= minimum:
            table[1] = node.together_delta, None
        tables.append(table)
    prefixes = [{0: (0, None)}]
    for root in roots:
        prefixes.append(_combine(prefixes[-1], tables[root], count))
    if count not in prefixes[-1]:
        raise ValueError('no eligible cut with requested group count and size')
    work = []
    remaining = count
    for index in range(len(roots), 0, -1):
        _, earlier = prefixes[index][remaining]
        work.append((roots[index - 1], remaining - earlier))
        remaining = earlier
    return prefixes[-1][count][0], tables, work


def _reconstruct(samples, nodes, tables, work):
    groups = []
    while work:
        index, quota = work.pop()
        if quota > 1:
            left, right = nodes[index].children
            _, first = tables[index][quota]
            work.extend(((left, first), (right, quota - first)))
            continue
        members = []
        stack = [index]
        while stack:
            child = stack.pop()
            if nodes[child].children:
                stack.extend(nodes[child].children)
            else:
                members.append(child)
        groups.append(sorted(members))
    return tuple(tuple(samples[i] for i in group) for group in sorted(groups))


def consensus_cut(consensus, count, *, min_size=1):
    """Find a least-disagreement cut within a complete-link consensus forest."""
    if type(count) is not int or type(min_size) is not int or min_size < 1:
        raise ValueError('expected integer group count and positive minimum size')
    if not len(consensus.groups) <= count <= len(consensus.samples) // min_size:
        raise ValueError('group count is outside the feasible range')
    base, nodes, roots = price_forest(consensus)
    delta, tables, work = _solve(nodes, roots, count, min_size)
    groups = _reconstruct(consensus.samples, nodes, tables, work)
    total = sum(pair.observed for pair in consensus.pair_evidence.values())
    return ConsensusCut(groups, base + delta, total)
