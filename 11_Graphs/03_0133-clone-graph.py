# 133. Clone Graph (Medium)
# https://leetcode.com/problems/clone-graph/
# https://neetcode.io/problems/clone-graph/question

"""
QUESTION

node is one node of a connected graph with two-way links. Each node has a val
and a list called neighbors. Make a full copy of the graph out of brand-new
nodes and return the copy of the node you were given. If node is None, return
None.

In the tests a graph is written as a list of neighbor lists. The first one
belongs to node 1, the second to node 2, and so on.

Example 1:
    graph = [[2, 4], [1, 3], [2, 4], [1, 3]]
    Answer: [[2, 4], [1, 3], [2, 4], [1, 3]]

Example 2:
    graph = [[]]
    Answer: [[]]

Example 3:
    graph = []
    Answer: []

Limits:
    0 <= number of nodes <= 100
    1 <= node.val <= 100
    No repeated links, and no node links to itself
"""

from __future__ import annotations

from _helpers import *


class Node:
    def __init__(self, val=0, neighbors=None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []


class Solution:
    def cloneGraph(self, node: 'Node') -> 'Node':
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([[2, 4], [1, 3], [2, 4], [1, 3]], [[2, 4], [1, 3], [2, 4], [1, 3]]),
    ([[]], [[]]),
    ([], []),
    ([[2], [1]], [[2], [1]]),
]


def call(adjacency):
    nodes = [Node(i + 1) for i in range(len(adjacency))]
    for node, neighbors in zip(nodes, adjacency):
        node.neighbors = [nodes[v - 1] for v in neighbors]
    start = Solution().cloneGraph(nodes[0] if nodes else None)
    if start is None:
        return []
    seen, queue = {start.val: start}, [start]
    for node in queue:
        if node in nodes:
            return "you returned an original node, not a copy"
        for other in node.neighbors:
            if other.val not in seen:
                seen[other.val] = other
                queue.append(other)
    return [[n.val for n in seen[v].neighbors] for v in sorted(seen)]



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def cloneGraph(self, node: "Node") -> "Node":
#         oldToNew = {}
#
#         def dfs(node):
#             if node in oldToNew:
#                 return oldToNew[node]
#
#             copy = Node(node.val)
#             oldToNew[node] = copy
#             for nei in node.neighbors:
#                 copy.neighbors.append(dfs(nei))
#             return copy
#
#         return dfs(node) if node else None
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
