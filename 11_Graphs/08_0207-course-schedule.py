# 207. Course Schedule (Medium)
# https://leetcode.com/problems/course-schedule/
# https://neetcode.io/problems/course-schedule/question

"""
QUESTION

There are numCourses courses, numbered from 0. A pair [a, b] in prerequisites
means you must finish course b before taking course a. Return True if it is
possible to finish every course, otherwise False.

Example 1:
    numCourses = 2
    prerequisites = [[1, 0]]
    Answer: True

Example 2:
    numCourses = 2
    prerequisites = [[1, 0], [0, 1]]
    Answer: False

Example 3:
    numCourses = 1
    prerequisites = []
    Answer: True

Limits:
    1 <= numCourses <= 1000
    0 <= len(prerequisites) <= 1000
    All pairs are different
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    (2, [[1, 0]], True),
    (2, [[1, 0], [0, 1]], False),
    (1, [], True),
    (4, [[1, 0], [2, 1], [3, 2], [1, 3]], False),
]


def call(numCourses, prerequisites):
    return Solution().canFinish(numCourses, prerequisites)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
#         # dfs
#         preMap = {i: [] for i in range(numCourses)}
#
#         # map each course to : prereq list
#         for crs, pre in prerequisites:
#             preMap[crs].append(pre)
#
#         visiting = set()
#
#         def dfs(crs):
#             if crs in visiting:
#                 return False
#             if preMap[crs] == []:
#                 return True
#
#             visiting.add(crs)
#             for pre in preMap[crs]:
#                 if not dfs(pre):
#                     return False
#             visiting.remove(crs)
#             preMap[crs] = []
#             return True
#
#         for c in range(numCourses):
#             if not dfs(c):
#                 return False
#         return True
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
