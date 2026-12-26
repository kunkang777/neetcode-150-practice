# More tests for 230. Kth Smallest Element in a Bst
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    ([2, 1], 1, 1),
    ([2, 1], 2, 2),
    ([1, None, 2], 2, 2),
    ([5, 3, 6, 2, 4, None, None, 1], 1, 1),
    ([5, 3, 6, 2, 4, None, None, 1], 6, 6),
    ([2, 1, 3], 2, 2),
    ([2, 1, 3], 3, 3),
    ([0], 1, 0),
    ([9, 7, 16, 6, 8, 10, None, 2, None, None, None, None, 12], 8, 16),
    ([25], 1, 25),
    ([19], 1, 19),
    ([28, 6, 29, 3, 16, None, None, None, None, 14, None, 8], 4, 14),
    ([6, None, 7], 1, 6),
    ([19, None, 25, None, 29], 1, 19),
    ([15, 11], 1, 11),
    ([11, 5, 14], 3, 14),
    ([12, 8, 27, 5, 9, 16, 28, None, None, None, None, None, 26], 1, 5),
    ([13, 8, 25], 1, 8),
    ([15, 11, 23, None, None, None, 28], 2, 15),
    ([7, 3, 16, None, None, 13, 20, 11, None, None, 22], 4, 13),
    ([15, 8, 26, 3, None, 25, 29, 0], 3, 8),
    ([6, 2, 28, None, None, 7, 29], 1, 2),
    ([29, 4, None, 0, 5, None, None, None, 10, None, 24, 14, 28], 1, 0),
    ([27, None, 29], 1, 27),
    ([0, None, 7], 1, 0),
    ([27, 3, None, None, 6, None, 20], 2, 6),
]

SPEED = []
