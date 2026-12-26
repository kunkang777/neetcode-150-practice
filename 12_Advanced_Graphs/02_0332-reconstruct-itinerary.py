# 332. Reconstruct Itinerary (Hard)
# https://leetcode.com/problems/reconstruct-itinerary/
# https://neetcode.io/problems/reconstruct-flight-path/question

"""
QUESTION

tickets is a list of flights [from, to] between airports. Starting at "JFK",
build a trip that uses every ticket exactly once, and return the airports in the
order you visit them. If several trips work, return the one that comes first in
alphabetical order. At least one trip always works.

Example 1:
    tickets = [
        ['MUC', 'LHR'],
        ['JFK', 'MUC'],
        ['SFO', 'SJC'],
        ['LHR', 'SFO'],
    ]
    Answer: ['JFK', 'MUC', 'LHR', 'SFO', 'SJC']

Example 2:
    tickets = [
        ['JFK', 'SFO'],
        ['JFK', 'ATL'],
        ['SFO', 'ATL'],
        ['ATL', 'JFK'],
        ['ATL', 'SFO'],
    ]
    Answer: ['JFK', 'ATL', 'JFK', 'SFO', 'ATL', 'SFO']

Example 3:
    tickets = [['JFK', 'KUL'], ['JFK', 'NRT'], ['NRT', 'JFK']]
    Answer: ['JFK', 'NRT', 'JFK', 'KUL']

Limits:
    1 <= len(tickets) <= 300
    from and to are always different
    Airports are three uppercase letters
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([['MUC', 'LHR'], ['JFK', 'MUC'], ['SFO', 'SJC'], ['LHR', 'SFO']], ['JFK', 'MUC', 'LHR', 'SFO', 'SJC']),
    ([['JFK', 'SFO'], ['JFK', 'ATL'], ['SFO', 'ATL'], ['ATL', 'JFK'], ['ATL', 'SFO']], ['JFK', 'ATL', 'JFK', 'SFO', 'ATL', 'SFO']),
    ([['JFK', 'KUL'], ['JFK', 'NRT'], ['NRT', 'JFK']], ['JFK', 'NRT', 'JFK', 'KUL']),
]


def call(tickets):
    return Solution().findItinerary(tickets)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def findItinerary(self, tickets: List[List[str]]) -> List[str]:
#         adj = {src: [] for src, dst in tickets}
#         res = []
#
#         for src, dst in tickets:
#             adj[src].append(dst)
#
#         for key in adj:
#             adj[key].sort()
#
#         def dfs(adj, src):
#             if src in adj:
#                 destinations = adj[src][:]
#                 while destinations:
#                     dest = destinations[0]
#                     adj[src].pop(0)
#                     dfs(adj, dest)
#                     destinations = adj[src][:]
#             res.append(src)
#
#         dfs(adj, "JFK")
#         res.reverse()
#
#         if len(res) != len(tickets) + 1:
#             return []
#
#         return res
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
