# More tests for 300. Longest Increasing Subsequence
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    ([4, 10, 4, 3, 8, 9], 3),
    ([1, 3, 6, 7, 9, 4, 10, 5, 6], 6),
    ([3, 2, 1], 1),
    ([1, 2, 3], 3),
    ([2, 2], 1),
    ([-2, -1], 2),
    ([10, 1, 2], 2),
    ([5, 6, 1, 2, 3], 3),
    ([1, 2, -10, -8, -7], 3),
    ([-4], 1),
    ([3], 1),
    ([-5, -4, 4, -5], 3),
    ([-6, -6, -3, 0, -1, 2, 6, 1, -6], 5),
    ([-4, 4, 5, 1, 4, -1, 6, 3], 4),
    ([-3], 1),
    ([-2, 4], 2),
    ([-1, 2, 6, 1, 6, -5, -3], 3),
    ([-2, 4, -5, 5, 5, 5], 3),
    ([-5, -5, 2, -6, 4, -5], 3),
    ([1, -1, 3, 4, 3, 0, -2, -3], 3),
    ([4, 1, 3, -4, -4, 3, 1, -1, -6], 2),
    ([1, 6, 6, 1, 4, 4, -6, 3], 2),
    ([3, -5, -2, -2, 0], 3),
    ([2], 1),
    ([-4, 4, 4, 4], 2),
    ([0, 2, -4, 1, -3], 2),
]

# Large inputs that catch slow answers: (inputs, expected answer).
SPEED = [
    (lambda: (ints(1000, -1000, 1000, 13),),
     lambda: 57),
    (lambda: (list(range(1000)),),
     lambda: 1000),
]
