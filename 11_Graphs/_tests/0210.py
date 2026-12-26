# More tests for 210. Course Schedule II
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    (3, [], True),
    (2, [[0, 1]], True),
    (3, [[0, 1], [1, 2], [2, 0]], False),
    (3, [[0, 1], [0, 2], [1, 2]], True),
    (4, [[0, 1], [2, 3], [3, 2]], False),
    (5, [[1, 4], [2, 4], [3, 1], [3, 2]], True),
    (3, [[1, 0], [1, 2], [0, 1]], False),
    (4, [[1, 0], [2, 1], [1, 2], [3, 0]], False),
    (3, [[1, 0], [2, 0]], True),
    (6, [[0, 1], [3, 2], [1, 3], [0, 4], [4, 1], [5, 0]], True),
    (6, [], True),
    (5, [[2, 3]], True),
    (6, [[1, 0], [5, 4], [0, 4], [0, 3], [5, 0], [2, 5], [2, 3], [4, 1]], False),
    (4, [[2, 1], [2, 3], [2, 0], [0, 3], [1, 3], [1, 0]], True),
    (4, [], True),
    (3, [[0, 1], [2, 0], [2, 1]], True),
    (3, [[0, 1], [0, 2]], True),
    (3, [[2, 1], [1, 0]], True),
    (4, [[1, 3], [2, 3], [0, 3], [1, 2]], True),
    (5, [[2, 4], [0, 1], [0, 3], [0, 2], [1, 0], [1, 2], [4, 3]], False),
    (4, [[2, 1], [3, 0], [3, 2], [1, 3], [3, 1]], False),
    (5, [[0, 2]], True),
    (5, [[3, 0], [1, 3], [1, 2], [2, 1]], False),
    (2, [], True),
    (6, [[3, 4], [1, 0], [4, 5]], True),
    (3, [[0, 2], [1, 2], [0, 1]], True),
]

# Large inputs that catch slow answers: (inputs, expected answer).
SPEED = [
    (lambda: (1000, [[i, i - 1] for i in range(1, 1000)]),
     lambda: True),
    (lambda: (500, [[2 * i + 2 + a, 2 * i + b] for i in range(249) for a in (0, 1) for b in (0, 1)]),
     lambda: True),
]
