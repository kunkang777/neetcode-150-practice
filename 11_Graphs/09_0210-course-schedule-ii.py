# 210. Course Schedule II (Medium)
# https://leetcode.com/problems/course-schedule-ii/
# https://neetcode.io/problems/course-schedule-ii/question

"""
QUESTION

There are numCourses courses, numbered from 0. A pair [a, b] in prerequisites
means you must finish course b before taking course a. Return an order in which
you can take every course. If several orders work, return any of them. If it's
impossible, return an empty list.

Example 1:
    numCourses = 2
    prerequisites = [[1, 0]]
    Answer: [0, 1]

Example 2:
    numCourses = 4
    prerequisites = [[1, 0], [2, 0], [3, 1], [3, 2]]
    Answer: [0, 1, 2, 3] or [0, 2, 1, 3]

Example 3:
    numCourses = 2
    prerequisites = [[0, 1], [1, 0]]
    Answer: []

Limits:
    1 <= numCourses <= 1000
    0 <= len(prerequisites) <= 1000
    All pairs are different
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
# True = a valid order exists (any valid one passes). False = you should return [].
TESTS = [
    (2, [[1, 0]], True),
    (4, [[1, 0], [2, 0], [3, 1], [3, 2]], True),
    (1, [], True),
    (2, [[0, 1], [1, 0]], False),
]


def call(numCourses, prerequisites):
    return Solution().findOrder(numCourses, prerequisites)


def check(order, possible, numCourses, prerequisites):
    if not possible:
        return order == []
    if sorted(order) != list(range(numCourses)):
        return False
    return all(order.index(before) < order.index(course) for course, before in prerequisites)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
#         prereq = {c: [] for c in range(numCourses)}
#         for crs, pre in prerequisites:
#             prereq[crs].append(pre)
#
#         output = []
#         visit, cycle = set(), set()
#
#         def dfs(crs):
#             if crs in cycle:
#                 return False
#             if crs in visit:
#                 return True
#
#             cycle.add(crs)
#             for pre in prereq[crs]:
#                 if dfs(pre) == False:
#                     return False
#             cycle.remove(crs)
#             visit.add(crs)
#             output.append(crs)
#             return True
#
#         for c in range(numCourses):
#             if dfs(c) == False:
#                 return []
#         return output
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call, check)
