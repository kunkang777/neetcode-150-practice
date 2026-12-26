# More tests for 261. Graph Valid Tree
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    (2, [], False),
    (2, [[0, 1]], True),
    (4, [[0, 1], [1, 2], [2, 0]], False),
    (3, [[0, 1], [1, 2], [2, 0]], False),
    (3, [[1, 0], [2, 0]], True),
    (5, [[0, 1], [0, 4], [1, 4], [2, 3]], False),
    (4, [[2, 3], [1, 2], [0, 1]], True),
    (2, [[1, 0]], True),
    (6, [[0, 3], [2, 3], [5, 3], [5, 2], [1, 2]], False),
    (3, [[1, 2], [2, 0]], True),
    (6, [[2, 0], [1, 0], [5, 4], [4, 0], [3, 4]], True),
    (5, [[0, 2], [4, 2], [1, 2], [3, 0]], True),
    (5, [[1, 4], [3, 1], [0, 4]], False),
    (5, [[4, 3], [1, 3], [2, 4]], False),
    (3, [[2, 1]], False),
    (4, [[2, 1], [3, 0]], False),
    (3, [[0, 1], [2, 0]], True),
    (3, [[1, 2], [0, 1]], True),
    (6, [[2, 1], [5, 1], [0, 3], [4, 2], [5, 4], [1, 3]], False),
    (4, [[1, 3], [2, 0], [0, 3]], True),
    (5, [[0, 4], [1, 0], [3, 4]], False),
    (6, [[1, 2], [4, 2], [0, 1], [3, 2]], False),
    (5, [[0, 4], [1, 0], [2, 4], [3, 4]], True),
    (6, [[0, 5], [4, 1], [1, 5], [3, 1], [2, 1]], True),
    (7, [[5, 0], [6, 2], [3, 1], [1, 2], [2, 0], [5, 4]], True),
    (5, [[3, 4], [1, 2], [2, 4], [4, 1]], False),
]

# Large inputs that catch slow answers: (inputs, expected answer).
SPEED = [
    (lambda: (2000, [[i, i + 1] for i in range(1999)]),
     lambda: True),
]
