# More tests for 1448. Count Good Nodes in Binary Tree
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    ([-1], 1),
    ([-5, -3, -6], 2),
    ([2, None, 4, 10, 8, None, None, 4], 4),
    ([1, 1, 1], 3),
    ([5, 4, 3], 1),
    ([1, 2, 3], 3),
    ([-1, 5, -2, 4, 4, 2, -2, None, None, -4, None, -2, 3, None, -2, 0, None, -1, None, -3, None, -4, -3, 3, None, None, None, None, None, None, None, 3, -3], 5),
    ([0, -1, 0], 2),
    ([-1, 0], 2),
    ([-1, 1, None, None, 3, -2, None, None, -3, None, -2, None, 2], 3),
    ([-3, None, 2, 1, None, 3], 3),
    ([0], 1),
    ([-2, None, 2], 2),
    ([2, None, 0, 3, 0, 2, None, 2, None, 0, None, None, -1, None, 1, None, None, -3], 3),
    ([0, -2, -1, None, None, 2, None, 2, None, None, 0], 3),
    ([-1, -2, 1, None, None, -3, -3], 2),
    ([0, 2, None, None, 0, 2, None, None, -3, None, 2], 4),
    ([1, None, -2], 1),
    ([-2, 3, 0, 2, None, None, -1, 3], 4),
    ([-2, -2, None, -1, 0, -3], 4),
    ([-1, None, -3, 3, None, -1, None, 2, None, 1, None, None, -2, -3, None, -2, None, None, -3], 2),
    ([3, -3], 1),
    ([1, -1, -2, None, 0, -1, None, 1, -1, None, None, 3], 3),
    ([-1, 1, 2, None, None, 0, 3, None, None, None, 0, 3, 0], 5),
    ([-3, 2, -3, -1], 3),
    ([-3, None, 1, 3], 3),
]

SPEED = []
