from fractions import Fraction
import unittest

from partition_metrics import PairBudgetExceeded, PairEvidence, best_overlap, evidence_consensus


class EvidenceConsensusTest(unittest.TestCase):
    def test_missing_pair_cannot_be_bridged(self):
        partitions = iter([{'a': 0, 'b': 0}, {'b': 0, 'c': 0}, {'z': 0}])
        result = evidence_consensus(partitions, minimum=1, max_pairs=2)
        self.assertEqual(result.samples, ('a', 'b', 'c', 'z'))
        self.assertEqual(result.groups, (('a', 'b'), ('c',), ('z',)))
        self.assertNotIn((0, 2), result.pair_evidence)
        self.assertEqual(result.pair_evidence[(1, 2)], PairEvidence(1, 1))

    def test_all_reported_merges_equal_the_minimum_cross_support(self):
        partitions = [{'a': 1, 'b': 1, 'c': 1, 'd': 2}, {'a': 1, 'b': 1, 'c': 2, 'd': 2},
                      {'c': 1, 'a': 1, 'b': 2}, {'d': 0, 'c': 0}]
        result = evidence_consensus(partitions, minimum='1/3', min_runs=2)
        by_node = {i: (i,) for i in range(len(result.samples))}
        for merge in result.merges:
            left, right = by_node.pop(merge.left), by_node.pop(merge.right)
            votes = [result.pair_evidence[tuple(sorted((i, j)))] for i in left for j in right]
            self.assertGreaterEqual(min(v.observed for v in votes), 2)
            self.assertEqual(merge.support, min(Fraction(v.together, v.observed) for v in votes))
            by_node[merge.joined] = (*left, *right)
        self.assertEqual(result.groups, (('a', 'b'), ('c', 'd')))
        self.assertEqual([m.support for m in result.merges], [Fraction(2, 3)] * 2)
        nested = evidence_consensus(partitions[:3], minimum='1/3', min_runs=2)
        # c,d now score 1/2, still above the weakest b,c edge.
        self.assertEqual(nested.groups, result.groups)
        partial = evidence_consensus([{k: v for k, v in run.items() if k != 'd'}
                                      for run in partitions], minimum='1/3', min_runs=2)
        self.assertEqual(partial.groups, (('a', 'b', 'c'),))
        self.assertEqual(partial.merges[-1].support, Fraction(1, 3))
        self.assertTrue(all((0, i) in result.pair_evidence for i in range(1, 4)))

    def test_sparse_budget_and_zero_vote_are_distinct_from_missing(self):
        result = evidence_consensus([{'a': 1, 'b': 2}, {'a': 2, 'c': 2}], minimum=0, max_pairs=2)
        self.assertEqual(result.pair_evidence[(0, 1)], PairEvidence(0, 1))
        self.assertNotIn((1, 2), result.pair_evidence)
        with self.assertRaises(PairBudgetExceeded) as fault:
            evidence_consensus([{'a': 1, 'b': 1}, {'c': 1, 'a': 1}], max_pairs=1)
        self.assertEqual((fault.exception.limit, fault.exception.run), (1, 1))

    def test_reports_can_be_compared_to_labeled_reference(self):
        reference = {'a': 'left', 'b': 'left', 'c': 'right'}
        result = evidence_consensus([reference])
        labels = {name: index for index, group in enumerate(result.groups) for name in group}
        self.assertEqual(best_overlap(reference, labels), {'left': Fraction(1), 'right': Fraction(1)})
