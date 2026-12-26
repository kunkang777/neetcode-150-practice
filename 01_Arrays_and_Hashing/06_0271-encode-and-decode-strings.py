# 271. Encode and Decode Strings (Medium)
# https://leetcode.com/problems/encode-and-decode-strings/
# https://neetcode.io/problems/string-encode-and-decode/question

"""
QUESTION

Write two functions that work as a pair:
- encode(strs) turns a list of strings into one single string.
- decode(s) turns that single string back into the original list.

The list you get back must be identical to the one you started with. The strings
can contain any character, including whatever you pick as a separator, and can
also be empty.

Example 1:
    strs = ['neet', 'code', 'love', 'you']
    Answer: ['neet', 'code', 'love', 'you']

Example 2:
    strs = ['we', 'say', ':', 'yes']
    Answer: ['we', 'say', ':', 'yes']

Example 3:
    strs = ['']
    Answer: ['']

Limits:
    0 <= len(strs) < 100
    0 <= len(strs[i]) < 200
    Any of the 256 ASCII characters can appear
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def encode(self, strs):
        # write your answer here
        pass

    def decode(self, s):
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    (['neet', 'code', 'love', 'you'], ['neet', 'code', 'love', 'you']),
    (['we', 'say', ':', 'yes'], ['we', 'say', ':', 'yes']),
    ([''], ['']),
    (['4#a', '', '#'], ['4#a', '', '#']),
]


def call(strs):
    codec = Solution()
    encoded = codec.encode(strs)
    if not isinstance(encoded, str):
        return "encode() must return one string"
    return codec.decode(encoded)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def encode(self, strs):
#         res = []
#         for s in strs:
#             res.append(str(len(s)))
#             res.append("#")
#             res.append(s)
#         return "".join(res)
#
#     def decode(self, s):
#         res = []
#         i = 0
#
#         while i < len(s):
#             j = i
#             while s[j] != '#':
#                 j += 1
#             length = int(s[i:j])
#             i = j + 1
#             j = i + length
#             res.append(s[i:j])
#             i = j
#
#         return res
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
