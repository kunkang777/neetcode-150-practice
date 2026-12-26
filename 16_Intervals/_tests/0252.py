# More tests for 252. Meeting Rooms
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    ([[1, 2]], True),
    ([[1, 5], [5, 10]], True),
    ([[5, 10], [1, 5]], True),
    ([[1, 5], [4, 10]], False),
    ([[9, 10], [4, 9], [4, 17]], False),
    ([[1, 10], [2, 3]], False),
    ([[0, 1], [2, 3], [4, 5]], True),
    ([[2, 15], [36, 45], [9, 29], [16, 23], [4, 9]], False),
    ([[18, 21], [10, 13], [10, 13], [19, 23]], False),
    ([[7, 11], [14, 16], [8, 11]], False),
    ([[11, 16], [15, 16]], False),
    ([[1, 4], [13, 15], [3, 7], [19, 22]], False),
    ([[5, 8]], True),
    ([[3, 5], [19, 23], [9, 14]], True),
    ([[11, 16]], True),
    ([[0, 2]], True),
    ([[19, 21], [20, 22], [2, 3], [17, 22]], False),
    ([[15, 19]], True),
    ([[12, 13], [5, 9]], True),
    ([[8, 11], [16, 18], [13, 18], [9, 11]], False),
    ([[17, 22]], True),
    ([[20, 21]], True),
    ([[9, 11], [12, 15]], True),
    ([[9, 10], [3, 8], [6, 11], [7, 8]], False),
    ([[14, 18], [1, 3]], True),
    ([[18, 20], [11, 13], [1, 5], [6, 11]], True),
]

# Large inputs that catch slow answers: (inputs, expected answer).
SPEED = [
    (lambda: ([[i, i + 1] for i in range(10000)],),
     lambda: True),
]
