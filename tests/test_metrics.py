from fractions import Fraction as F
from unittest import TestCase

import partition_metrics as pm


class ClusterTest(TestCase):
    def setUp(self):
        self.points = [(0,), (1,), (4,), (5,)]
        self.labels = [0, 0, 1, 1]

    def test_shape_metrics(self):
        scores, avg = pm.silhouette(self.points, self.labels)
        self.assertAlmostEqual(scores[0], 1 - 1 / 4.5)
        self.assertGreater(avg, 0.7)
        self.assertEqual(pm.dunn_index(self.points, self.labels), 3)
        self.assertEqual(pm.davies_bouldin(self.points, self.labels), 0.25)
        self.assertAlmostEqual(pm.calinski_harabasz(self.points, self.labels), 32)
        self.assertEqual(pm.medoids(self.points, self.labels), {0: 0, 1: 2})

    def test_label_metrics(self):
        a = {'a': 1, 'b': 1, 'c': 2}
        b = {'c': 7, 'a': 8, 'b': 8}
        self.assertEqual(pm.adjusted_rand(a, b), 1)
        self.assertEqual(pm.v_measure(a, b), (1, 1, 1))
        self.assertEqual(pm.bcubed(a, b), (1, 1, 1))
        self.assertEqual(pm.variation_of_information(a, b), 0)
        self.assertEqual(pm.adjusted_rand(a, {'a': 1, 'b': 2, 'c': 1}), F(-1, 2))
        self.assertEqual(pm.purity(a, {'a': 1, 'b': 2, 'c': 1}), F(2, 3))

    def test_ensemble_and_hierarchy(self):
        results = [{'a': 0, 'b': 0}, {'b': 'x', 'c': 'x'}]
        _, table = pm.coassociation(results)
        self.assertIsNone(table['a', 'c'])
        self.assertEqual(len(set(pm.consensus(results).values())), 1)
        history = [pm.Merge(0, 1, 1), pm.Merge(2, 3, 2), pm.Merge(4, 5, 3)]
        self.assertEqual(pm.threshold_cut(4, history, 2), (0, 0, 2, 2))
