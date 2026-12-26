# More tests for 70. Climbing Stairs
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    (4, 5),
    (6, 13),
    (7, 21),
    (8, 34),
    (15, 987),
    (20, 10946),
]

# Large inputs that catch slow answers: (inputs, expected answer).
SPEED = [
    (lambda: (45,),
     lambda: 1836311903),
]
