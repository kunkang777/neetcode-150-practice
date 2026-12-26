# 125. Valid Palindrome (Easy)
# https://leetcode.com/problems/valid-palindrome/
# https://neetcode.io/problems/is-palindrome/question

"""
QUESTION

Return True if s reads the same forwards and backwards once you ignore
upper/lower case and skip everything that isn't a letter or a digit. Otherwise
return False. If nothing is left after skipping, it counts as a palindrome.

Example 1:
    s = 'A man, a plan, a canal: Panama'
    Answer: True

Example 2:
    s = 'race a car'
    Answer: False

Example 3:
    s = ' '
    Answer: True

Limits:
    1 <= len(s) <= 1000
    Printable ASCII characters
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def isPalindrome(self, s: str) -> bool:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ('A man, a plan, a canal: Panama', True),
    ('race a car', False),
    (' ', True),
    ('0P', False),
]


def call(s):
    return Solution().isPalindrome(s)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def isPalindrome(self, s: str) -> bool:
#         new = ''
#         for a in s:
#             if a.isalpha() or a.isdigit():
#                 new += a.lower()
#         return (new == new[::-1])
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
