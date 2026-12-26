# More tests for 104. Maximum Depth of Binary Tree
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    ([1, 2], 2),
    ([1, 2, 3], 2),
    ([1, 2, None, 3], 3),
    ([1, None, 2, None, 3], 3),
    ([1, 2, 3, 4, None, None, 5], 3),
    ([-8], 1),
    ([-3, -6, -2, 5, None, None, 9, None, -5, None, 4], 4),
    ([1, -4, None, -7, 0, None, None, 6], 4),
    ([-8, 3, 2, None, None, None, -5, -2, None, -2, None, 8, None, 0], 7),
    ([-4, -1, 8, None, 3, None, None, -4, None, -7, 3, -9], 6),
    ([6, 3, 5, None, -9, -4, 6, -9, None, None, None, 4, -5], 4),
    ([3, None, 5, 9, -8, -1, 1, None, 9, None, 1], 5),
    ([-3, -8], 2),
    ([-1, -9, 1, -9, None, None, None, -1, None, -2, 1], 5),
    ([8, -2], 2),
    ([0, None, 4, 2, -5, -6, None, 0, None, -1], 5),
    ([-7, -7, -4, None, 5, -4, -8], 3),
    ([1, 4, None, None, -8], 3),
    ([4, None, 3], 2),
    ([-6, 4, None, 7, None, -1, None, 2, -6], 5),
    ([2], 1),
    ([-8, 5, -6, 2, -3, None, None, 9, -1, None, None, None, None, None, 5, 7, None, None, -8], 7),
    ([-5, None, -3, None, -3, -9, None, None, 6, 7, 5, 8, None, None, None, 9, 7], 8),
    ([-3, 2, None, None, 3, 4, None, 9, None, -3], 6),
    ([6, None, -5, -9, None, -3, 2], 4),
    ([-9, None, -2, None, -6, None, -1, None, -3, None, 0], 6),
]

# Large inputs that catch slow answers: (inputs, expected answer).
SPEED = [
    (lambda: ([v for i in range(100) for v in (([i] if i == 0 else [i, None]))],),
     lambda: 100),
]
