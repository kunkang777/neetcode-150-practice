# 49. Group Anagrams (Medium)
# https://leetcode.com/problems/group-anagrams/
# https://neetcode.io/problems/anagram-groups/question

"""
QUESTION

Sort a list of words into groups, where all the words in a group are anagrams of
each other (same letters, different order). Return the list of groups. The order
of the groups, and of the words inside them, doesn't matter.

Example 1:
    strs = ['eat', 'tea', 'tan', 'ate', 'nat', 'bat']
    Answer: [['ate', 'eat', 'tea'], ['nat', 'tan'], ['bat']]

Example 2:
    strs = ['']
    Answer: [['']]

Example 3:
    strs = ['a']
    Answer: [['a']]

Limits:
    1 <= len(strs) <= 10,000
    0 <= len(strs[i]) <= 100
    Lowercase English letters only
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    (['eat', 'tea', 'tan', 'ate', 'nat', 'bat'], [['ate', 'eat', 'tea'], ['nat', 'tan'], ['bat']]),
    ([''], [['']]),
    (['a'], [['a']]),
]


def call(strs):
    return Solution().groupAnagrams(strs)


def check(got, expected, *args):  # order does not matter
    return anyorder_nested(got) == anyorder_nested(expected)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
#         groups = {}
#
#         # Iterate over strings
#         for s in strs: # O(m)
#             count = {}
#
#             # Count frequency of each character
#             for char in s: # O(n)
#                 count[char] = count.get(char, 0) + 1
#
#             # Convert count Dict to List, sort it, and then convert to Tuple (we cannot use dicts or lists as keys in a hashmap)
#             tup = tuple(sorted(count.items())) # O(1) because there is limited amount of possible keys in the alphabet -> O(26) + O(26*log26) + O(26)
#
#             if tup in groups:
#                 groups[tup].append(s)
#             else:
#                 groups[tup] = [s] 
#
#         return list(groups.values())
#
#     def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
#         ans = collections.defaultdict(list)
#
#         for s in strs:
#             count = [0] * 26
#             for c in s:
#                 count[ord(c) - ord("a")] += 1
#             ans[tuple(count)].append(s)
#         return list(ans.values())
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call, check)
