# More tests for 199. Binary Tree Right Side View
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    ([1], [1]),
    ([1, None, 2], [1, 2]),
    ([1, 2, 3], [1, 3]),
    ([1, 2, None, 3], [1, 2, 3]),
    ([1, None, 2, None, 3], [1, 2, 3]),
    ([1, 2, 3, 4], [1, 3, 4]),
    ([1, 2, 3, None, 5], [1, 3, 5]),
    ([1, 2, 3, 4, None, None, None, 5], [1, 3, 4, 5]),
    ([1, 1], [1, 1]),
    ([8, 1, None, None, 5], [8, 1, 5]),
    ([7, 6, 0, -8, -3, None, 7, -4, None, 1, 4], [7, 0, 7, 4]),
    ([-5, -3, None, 2, 6, None, 9, None, None, None, 3, -2, 4, None, None, 9, -7], [-5, -3, 6, 9, 3, 4, -7]),
    ([8, -4], [8, -4]),
    ([0, -7, 7, -6], [0, 7, -6]),
    ([2, 4, 5, None, -5, None, None, -4, None, None, -8], [2, 5, -5, -4, -8]),
    ([-5, None, -9], [-5, -9]),
    ([1, -2, None, 6, 1, None, -3], [1, -2, 1, -3]),
    ([0, 2, 9, None, 2, 2, 2, None, None, -9, None, None, 0, None, None, 6, None, 1], [0, 9, 2, 0, 6, 1]),
    ([6], [6]),
    ([-7], [-7]),
    ([-6, None, 9, 9, 4, None, -7, None, None, -4, None, -4, -1, None, None, None, -2], [-6, 9, 4, -7, -4, -1, -2]),
    ([5, -2, None, 8, 4, None, -4, None, None, None, -1, None, -8], [5, -2, 4, -4, -1, -8]),
    ([3, None, -6, None, -7], [3, -6, -7]),
    ([4, -3, 4, None, None, None, 3, -1, None, 1], [4, 4, 3, -1, 1]),
    ([-7, None, -2, -1, 4, 1, None, None, None, 1, None, -4, 1], [-7, -2, 4, 1, 1, 1]),
    ([-4, 0, 5], [-4, 5]),
]

SPEED = []
