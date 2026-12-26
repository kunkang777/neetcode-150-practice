# More tests for 543. Diameter of Binary Tree
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    ([1, None, 2], 1),
    ([1, 2, 3], 2),
    ([1, 2, None, 3, 4, 5, None, None, 6], 4),
    ([1, 2, None, 3, None, 4], 3),
    ([4, -7, -3, None, None, -9, -3, 9, -7, -4, None, 6, None, -6, -6, None, None, 0, 6, 5, None, 9, None, None, -1, -4, None, None, None, -2], 8),
    ([1, 2, 3, 4, None, None, 5], 4),
    ([-1, 1, None, 4, None, None, -8, -7, 4, -8, -7, -4, None, -4, None, None, None, None, None, 9], 7),
    ([1, 8, -8, None, -5, -3, 0, None, 0, None, None, -5, None, 5, -1, None, None, -8, None, None, None, None, -1], 9),
    ([-2, None, 3, 7], 2),
    ([-7, 2, 6, 9, 3, -7, 8, None, 4, -1, None, None, 8, None, None, None, None, None, 7], 7),
    ([6, None, -9], 1),
    ([8, 6, -8, None, 1, None, None, None, 2, -1, -4, 2], 6),
    ([-3, 8, -5, None, None, None, 0, -2, None, 5], 5),
    ([-5, 5, 8, 4, 2], 3),
    ([0, None, 6], 1),
    ([-4, None, 3, -9, 6, 7, None, None, -8, None, None, -5], 5),
    ([-2, -6, -5], 2),
    ([-7], 0),
    ([9, 6, None, 5, 3, None, None, -9], 3),
    ([9, 3, 2, 1, None, None, None, 6, 8, -5, None, None, 3, -5, 2, None, None, 4], 7),
    ([-9, None, 8], 1),
    ([8, None, 8, 2, None, 1], 3),
    ([-2, -5, None, None, -8, None, 5], 3),
    ([-6, 8, -7, None, 1, None, -4, -3, None, 7, None, None, 6], 7),
    ([3, 5, 7, 7, -5, 7, -9, None, None, None, -6, -1, None, None, 6, None, 6], 7),
    ([-7, None, 6, 4], 2),
]

SPEED = []
