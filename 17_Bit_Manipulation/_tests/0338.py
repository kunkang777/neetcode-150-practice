# More tests for 338. Counting Bits
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    (1, [0, 1]),
    (3, [0, 1, 1, 2]),
    (4, [0, 1, 1, 2, 1]),
    (7, [0, 1, 1, 2, 1, 2, 2, 3]),
    (8, [0, 1, 1, 2, 1, 2, 2, 3, 1]),
    (15, [0, 1, 1, 2, 1, 2, 2, 3, 1, 2, 2, 3, 2, 3, 3, 4]),
    (16, [0, 1, 1, 2, 1, 2, 2, 3, 1, 2, 2, 3, 2, 3, 3, 4, 1]),
    (17, [0, 1, 1, 2, 1, 2, 2, 3, 1, 2, 2, 3, 2, 3, 3, 4, 1, 2]),
    (33, [0, 1, 1, 2, 1, 2, 2, 3, 1, 2, 2, 3, 2, 3, 3, 4, 1, 2, 2, 3, 2, 3, 3, 4, 2, 3, 3, 4, 3, 4, 4, 5, 1, 2]),
]

# Large inputs that catch slow answers: (inputs, expected answer).
SPEED = [
    (lambda: (1000,),
     lambda: [bin(i).count('1') for i in range(1001)]),
]
