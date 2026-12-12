"""Manage live complete-link scores and a queue of merge candidates."""
from heapq import heappop, heappush


class LinkCandidates:
    def __init__(self, size):
        self.neighbors = {node: {} for node in range(size)}
        self.queue = []

    def connect(self, left, right, score):
        self.neighbors[left][right] = self.neighbors[right][left] = score
        low, high = sorted((left, right))
        heappush(self.queue, (-score, low, high))

    def pop(self):
        while self.queue:
            score, left, right = heappop(self.queue)
            if left in self.neighbors and right in self.neighbors:
                return left, right, -score
        return None

    def replace_pair(self, left, right, joined):
        left_scores = self.neighbors.pop(left)
        right_scores = self.neighbors.pop(right)
        shared = left_scores.keys() & right_scores.keys()
        for node in left_scores:
            if node != right:
                self.neighbors[node].pop(left)
        for node in right_scores:
            if node != left:
                self.neighbors[node].pop(right)
        self.neighbors[joined] = {}
        # Complete-link eligibility requires every pair across the joined cluster.
        for node in shared:
            self.connect(joined, node, min(left_scores[node], right_scores[node]))
