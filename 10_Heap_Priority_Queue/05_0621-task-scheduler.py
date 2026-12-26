# 621. Task Scheduler (Medium)
# https://leetcode.com/problems/task-scheduler/
# https://neetcode.io/problems/task-scheduling/question

"""
QUESTION

tasks is a list of jobs, each named by an uppercase letter. A processor does one
job per turn, in any order you like, or sits idle for a turn. After doing a job,
it must wait at least n turns before doing another job with the same letter.
Return the fewest turns needed to finish everything.

Example 1:
    tasks = ['A', 'A', 'A', 'B', 'B', 'B']
    n = 2
    Answer: 8

Example 2:
    tasks = ['A', 'C', 'A', 'B', 'D', 'B']
    n = 1
    Answer: 6

Example 3:
    tasks = ['A', 'A', 'A', 'B', 'B', 'B']
    n = 0
    Answer: 6

Limits:
    1 <= len(tasks) <= 10,000
    0 <= n <= 100
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    (['A', 'A', 'A', 'B', 'B', 'B'], 2, 8),
    (['A', 'C', 'A', 'B', 'D', 'B'], 1, 6),
    (['A', 'A', 'A', 'B', 'B', 'B'], 0, 6),
    (['A', 'A', 'A', 'B', 'B', 'B'], 3, 10),
]


def call(tasks, n):
    return Solution().leastInterval(tasks, n)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def leastInterval(self, tasks: List[str], n: int) -> int:
#         count = Counter(tasks)
#         maxHeap = [-cnt for cnt in count.values()]
#         heapq.heapify(maxHeap)
#
#         time = 0
#         q = deque()  # pairs of [-cnt, idleTime]
#         while maxHeap or q:
#             time += 1
#
#             if not maxHeap:
#                 time = q[0][1]
#             else:
#                 cnt = 1 + heapq.heappop(maxHeap)
#                 if cnt:
#                     q.append([cnt, time + n])
#             if q and q[0][1] == time:
#                 heapq.heappush(maxHeap, q.popleft()[0])
#         return time
#
#
# # Greedy algorithm
# class Solution(object):
#     def leastInterval(self, tasks: List[str], n: int) -> int:
#         counter = collections.Counter(tasks)
#         max_count = max(counter.values())
#         min_time = (max_count - 1) * (n + 1) + \
#                     sum(map(lambda count: count == max_count, counter.values()))
#
#         return max(min_time, len(tasks))
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
