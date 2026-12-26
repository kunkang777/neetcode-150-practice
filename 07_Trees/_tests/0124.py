# More tests for 124. Binary Tree Maximum Path Sum
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    ([1], 1),
    ([-2, -1], -1),
    ([-1, -2, -3], -1),
    ([1, -2, 3], 4),
    ([1, -2, -3, 1, 3, -2, None, -1], 3),
    ([5, 4, 8, 11, None, 13, 4, 7, 2, None, None, None, 1], 48),
    ([9, 6, -3, None, None, -6, 2, None, None, 2, None, -6, -6, -6], 16),
    ([0], 0),
    ([-1, 5, None, 4, None, None, 2, -4], 11),
    ([1, 2, None, 3, None, 4], 10),
    ([2, 8, -9, None, 3, None, -8, None, None, 3], 13),
    ([3, None, 9, 5, None, -8, None, -1, 5, None, None, None, -5, None, 3, 7], 19),
    ([9, -1, 3, 4, None, None, 5, 6, None, 5, None, 2], 33),
    ([-4, 0, 6, None, None, None, 4], 10),
    ([-8], -8),
    ([1, 2, None, 6, -7, None, -5, None, None, None, 6, -7], 10),
    ([1, None, -8, 8, None, None, 2], 10),
    ([4, None, -1, None, -4, 4, 2, 4, 8], 16),
    ([6, -5, -1, None, -5, -9, 0, None, None, None, None, 3, None, None, 2], 10),
    ([9, 1, 9, -8, 6, None, None, None, None, 9], 34),
    ([8], 8),
    ([7, -5, None, None, -4], 7),
    ([9, -6, None, -5, None, 5, -7, None, 2, None, None, -9, None, None, -8], 9),
    ([0, 6, -1, None, -3, None, None, None, -6, None, -6], 6),
    ([-1, None, -8, 0, -5, 6, 0, -7, None, None, None, None, None, -8, None, 4], 6),
    ([-7, 7, 2, 0, -3, None, -6, 6, None, None, 1, None, None, 2], 15),
]

SPEED = []
