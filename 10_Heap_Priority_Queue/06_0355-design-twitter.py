# 355. Design Twitter (Medium)
# https://leetcode.com/problems/design-twitter/
# https://neetcode.io/problems/design-twitter-feed/question

"""
QUESTION

Build a tiny version of Twitter:
- postTweet(userId, tweetId) posts a tweet.
- getNewsFeed(userId) returns up to 10 tweet ids, newest first, from the user
  and everyone they follow.
- follow(followerId, followeeId) makes the first user follow the second.
- unfollow(followerId, followeeId) undoes that.

Example:
    Twitter()
    postTweet(1, 5)
    getNewsFeed(1) -> [5]
    follow(1, 2)
    postTweet(2, 6)
    getNewsFeed(1) -> [6, 5]
    unfollow(1, 2)
    getNewsFeed(1) -> [5]

Limits:
    1 <= user ids <= 500
    0 <= tweetId <= 10,000
    Every tweet id is different
    Users never follow themselves
    At most 30,000 calls
"""

from __future__ import annotations

from _helpers import *


class Twitter:
    def __init__(self):
        # write your answer here
        pass

    def postTweet(self, userId: int, tweetId: int) -> None:
        # write your answer here
        pass

    def getNewsFeed(self, userId: int) -> List[int]:
        # write your answer here
        pass

    def follow(self, followerId: int, followeeId: int) -> None:
        # write your answer here
        pass

    def unfollow(self, followerId: int, followeeId: int) -> None:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (operations, arguments for each operation, expected results).
TESTS = [
    (['Twitter', 'postTweet', 'getNewsFeed', 'follow', 'postTweet', 'getNewsFeed', 'unfollow', 'getNewsFeed'], [[], [1, 5], [1], [1, 2], [2, 6], [1], [1, 2], [1]], [None, None, [5], None, None, [6, 5], None, [5]]),
]


def call(operations, arguments):
    return run_operations(Twitter, operations, arguments)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Twitter:
#     def __init__(self):
#         self.count = 0
#         self.tweetMap = defaultdict(list)  # userId -> list of [count, tweetIds]
#         self.followMap = defaultdict(set)  # userId -> set of followeeId
#
#     def postTweet(self, userId: int, tweetId: int) -> None:
#         self.tweetMap[userId].append([self.count, tweetId])
#         self.count -= 1
#
#     def getNewsFeed(self, userId: int) -> List[int]:
#         res = []
#         minHeap = []
#
#         self.followMap[userId].add(userId)
#         for followeeId in self.followMap[userId]:
#             if followeeId in self.tweetMap:
#                 index = len(self.tweetMap[followeeId]) - 1
#                 count, tweetId = self.tweetMap[followeeId][index]
#                 heapq.heappush(minHeap, [count, tweetId, followeeId, index - 1])
#
#         while minHeap and len(res) < 10:
#             count, tweetId, followeeId, index = heapq.heappop(minHeap)
#             res.append(tweetId)
#             if index >= 0:
#                 count, tweetId = self.tweetMap[followeeId][index]
#                 heapq.heappush(minHeap, [count, tweetId, followeeId, index - 1])
#         return res
#
#     def follow(self, followerId: int, followeeId: int) -> None:
#         self.followMap[followerId].add(followeeId)
#
#     def unfollow(self, followerId: int, followeeId: int) -> None:
#         if followeeId in self.followMap[followerId]:
#             self.followMap[followerId].remove(followeeId)
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
