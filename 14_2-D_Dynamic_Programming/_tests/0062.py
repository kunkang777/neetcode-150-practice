# More tests for 62. Unique Paths
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    (1, 5, 1),
    (5, 1, 1),
    (2, 2, 2),
    (3, 3, 6),
    (10, 10, 48620),
    (4, 6, 56),
    (9, 4, 165),
    (9, 3, 45),
    (4, 11, 286),
    (10, 8, 11440),
    (1, 12, 1),
    (12, 8, 31824),
    (8, 12, 31824),
    (12, 10, 167960),
]

# Large inputs that catch slow answers: (inputs, expected answer).
SPEED = [
    (lambda: (100, 100),
     lambda: 22750883079422934966181954039568885395604168260154104734000),
]
