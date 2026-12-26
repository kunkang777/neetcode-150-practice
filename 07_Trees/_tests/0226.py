# More tests for 226. Invert Binary Tree
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    ([1], [1]),
    ([1, 2], [1, None, 2]),
    ([1, None, 2], [1, 2]),
    ([1, 2, 3], [1, 3, 2]),
    ([1, 2, None, 3], [1, None, 2, None, 3]),
    ([1, None, 2, None, 3], [1, 2, None, 3]),
    ([1, 2, 3, 4, None, None, 5], [1, 3, 2, 5, None, None, 4]),
    ([1, 1, 1, None, 2], [1, 1, 1, None, None, 2]),
    ([-5, 2, 6, None, None, 6, -7, None, -2, -8, None, None, None, None, 1], [-5, 6, 2, -7, 6, None, None, None, -8, -2, None, 1]),
    ([5, None, 5, None, 1, 1], [5, 5, None, 1, None, None, 1]),
    ([-4, -8, 4, None, None, -7, None, -7, -2, None, -1], [-4, 4, -8, None, -7, None, None, -2, -7, None, None, -1]),
    ([9, None, -4, -2], [9, -4, None, None, -2]),
    ([-5, -7], [-5, None, -7]),
    ([-1, 5, 6, None, 3, -7, None, None, -4, None, 4, None, None, None, 6], [-1, 6, 5, None, -7, 3, None, 4, None, -4, None, 6]),
    ([2, None, -5, 6, None, -2], [2, -5, None, None, 6, None, -2]),
    ([-8], [-8]),
    ([1, -9, -3, 7, None, None, None, -6, 2, -6], [1, -3, -9, None, None, None, 7, 2, -6, None, None, None, -6]),
    ([1, None, -5, 8, None, -8, None, 0, 7, None, None, 9, None, -8], [1, -5, None, None, 8, None, -8, 7, 0, None, 9, None, None, None, -8]),
    ([-6, -5, None, None, -8, -9], [-6, None, -5, -8, None, None, -9]),
    ([-8, -3, 2, None, 5, None, 3, None, 3, -1], [-8, 2, -3, 3, None, 5, None, None, -1, 3]),
    ([7, 6, -7, None, -7, None, 7, None, -5, -7, None, -9, None, -6], [7, -7, 6, 7, None, -7, None, None, -7, -5, None, None, -6, None, -9]),
    ([-9, -5, None, None, -3, 2], [-9, None, -5, -3, None, None, 2]),
    ([-1, -2, None, None, 7, -1, 9, 0, 7, None, None, 5, None, None, -3], [-1, None, -2, 7, None, 9, -1, None, None, 7, 0, -3, None, None, 5]),
    ([-4, None, 8, None, 8], [-4, 8, None, 8]),
    ([2, 8, None, 3, -1, None, -5, None, None, 1], [2, None, 8, -1, 3, None, None, -5, None, None, 1]),
    ([-2, None, -4, None, 2, None, 2, 9, 3, None, 1, None, None, -5, None, -1], [-2, -4, None, 2, None, 2, None, 3, 9, None, None, 1, None, None, -5, None, -1]),
]

SPEED = []
