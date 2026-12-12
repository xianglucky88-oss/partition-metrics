from itertools import combinations, product
from random import Random
from unittest import TestCase

from partition_metrics import consensus_cut, evidence_consensus


def enumerate_cuts(tree):
    choices = {i: [((name,),)] for i, name in enumerate(tree.samples)}
    for merge in tree.merges:
        left, right = choices.pop(merge.left), choices.pop(merge.right)
        splits = [a + b for a, b in product(left, right)]
        choices[merge.joined] = splits + [(sum(splits[0], ()),)]
    for forest in product(*choices.values()):
        yield sum(forest, ())


def direct_cost(groups, runs):
    labels = {item: i for i, group in enumerate(groups) for item in group}
    return sum((labels[x] == labels[y]) != (run[x] == run[y])
               for run in runs for x, y in combinations(run, 2))


class ConsensusCutTest(TestCase):
    def test_compare_all_cuts_to_raw_votes_including_absent_samples(self):
        rng = Random(212)
        for _ in range(40):
            runs = [{x: rng.randrange(3) for x in range(8) if rng.random() < .75} for _ in range(4)]
            tree = evidence_consensus(runs, minimum=0)
            best = {}
            for cut in enumerate_cuts(tree):
                cost = direct_cost(cut, runs)
                for minimum in range(1, min(map(len, cut)) + 1):
                    key = len(cut), minimum
                    best[key] = min(best.get(key, cost), cost)
            for (count, minimum), expected in best.items():
                cut = consensus_cut(tree, count, min_size=minimum)
                self.assertEqual(len(cut.groups), count)
                self.assertGreaterEqual(min(map(len, cut.groups)), minimum)
                self.assertEqual(cut.disagreements, expected)
                self.assertEqual(direct_cost(cut.groups, runs), expected)
                self.assertEqual(cut.total_votes, sum(len(run) * (len(run) - 1) // 2 for run in runs))

    def test_disconnected_roots_and_impossible_minimum(self):
        tree = evidence_consensus([dict.fromkeys('abc'), dict.fromkeys('de')])
        self.assertEqual(consensus_cut(tree, 2).disagreements, 0)
        with self.assertRaises(ValueError):
            consensus_cut(tree, 1)
        tree = evidence_consensus([dict.fromkeys('abc'), dict.fromkeys('def')])
        with self.assertRaises(ValueError):
            consensus_cut(tree, 3, min_size=2)
        self.assertEqual(consensus_cut(evidence_consensus([]), 0).groups, ())

    def test_vote_count_can_outweigh_the_highest_support(self):
        runs = [dict.fromkeys('ab')] + [dict.fromkeys('cd')] * 8 + [{'c': 0, 'd': 1}]
        tree = evidence_consensus(runs)
        self.assertEqual(tree.merges[0].support, 1)
        result = consensus_cut(tree, 3)
        self.assertEqual(result.groups, (('a',), ('b',), ('c', 'd')))
        self.assertEqual(result.disagreements, 2)

    def test_disjoint_runs_stay_sparse_for_4096_samples(self):
        runs = (dict.fromkeys(range(start, start + 16)) for start in range(0, 4096, 16))
        forest = evidence_consensus(runs, max_pairs=256 * 120)
        self.assertEqual((len(forest.pair_evidence), len(forest.groups)), (30720, 256))
        result = consensus_cut(forest, 256, min_size=16)
        self.assertEqual((result.disagreements, result.total_votes), (0, 30720))
        self.assertEqual(result.groups, forest.groups)
