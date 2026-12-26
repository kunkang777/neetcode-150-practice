# More tests for 746. Min Cost Climbing Stairs
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    ([10, 15], 10),
    ([15, 10], 10),
    ([1, 2, 3], 2),
    ([0, 1, 2, 2], 2),
    ([5, 1, 1, 5], 2),
    ([0, 0, 0, 1], 0),
    ([1, 0, 0, 0], 0),
    ([4, 1], 1),
    ([2, 9, 3, 0, 2, 7], 7),
    ([2, 5, 4, 7, 0], 6),
    ([5, 6, 7, 1, 8], 7),
    ([7, 7, 2, 3, 7], 10),
    ([2, 3], 2),
    ([2, 7, 8, 3, 9, 2, 3, 2], 14),
    ([2, 6, 3, 0, 2], 5),
    ([9, 2, 9, 5, 2, 2, 8], 9),
    ([6, 4, 4, 7, 2, 9], 10),
    ([0, 3, 9], 3),
    ([1, 8, 0, 2, 5, 2, 9, 7], 12),
    ([9, 1, 5, 7, 3], 8),
    ([3, 8, 3, 5, 4, 0, 8], 10),
    ([2, 8, 1, 5, 1, 5, 1], 5),
    ([9, 8, 7], 8),
    ([4, 0], 0),
    ([2, 3, 4], 3),
    ([6, 7, 2, 4, 6], 11),
]

# Large inputs that catch slow answers: (inputs, expected answer).
SPEED = [
    (lambda: (ints(100, 0, 100, 10),),
     lambda: 2020),
]
