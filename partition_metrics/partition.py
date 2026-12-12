from collections import defaultdict


def memberships(labels):
    groups = defaultdict(list)
    for i, label in enumerate(labels):
        groups[label].append(i)
    return dict(groups)
