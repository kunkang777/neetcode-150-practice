# More tests for 235. Lowest Common Ancestor of a Binary Search Tree
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    ([2, 1], 1, 2, 2),
    ([2, 1, 3], 1, 3, 2),
    ([2, 1, 3], 3, 1, 2),
    ([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 3, 5, 4),
    ([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 0, 5, 2),
    ([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 7, 9, 8),
    ([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 4, 2, 2),
    ([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 9, 0, 6),
    ([1, None, 2, None, 3], 2, 3, 2),
    ([8, 3, 16, None, 4, None, 19], 16, 19, 16),
    ([2, -3, 15, -9, -1, 4, 18], 4, -1, 2),
    ([8, None, 15], 8, 15, 8),
    ([-7, None, 19, -6, None, None, -5, None, 11, -1, 14, None, 10], -6, 14, -6),
    ([8, -9, 10, None, -3, None, 14, -5, 2, None, 17, None, None, 1], -9, 8, 8),
    ([14, -3, 15, None, 3, None, 18, None, 13, 16, None, 10, None, None, 17], 13, 15, 14),
    ([-8, None, 1, 0, 7, None, None, 5, 10, None, None, 9, 11, None, None, None, 14], -8, 0, -8),
    ([-8, None, 9], 9, -8, -8),
    ([-3, None, 4, 3, 7], 4, 3, 4),
    ([-3, -8, 18, None, None, 3, None, None, 10, None, 13, None, 17], 13, -8, -3),
    ([5, None, 12], 5, 12, 5),
    ([1, 0, 18, -4, None, 10, 19, None, None, 3, 11, None, None, None, 9], 1, 10, 1),
    ([7, None, 10], 7, 10, 7),
    ([3, -3], -3, 3, 3),
    ([-6, -8], -6, -8, -6),
    ([-5, -7, 11, None, None, 9, 18, -3, 10], 18, 11, 11),
    ([6, 1], 6, 1, 6),
]

SPEED = []
