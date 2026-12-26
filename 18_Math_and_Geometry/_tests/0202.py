# More tests for 202. Happy Number
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    (3, False),
    (4, False),
    (10, True),
    (13, True),
    (20, False),
    (100, True),
    (1000, True),
    (116, False),
    (999, False),
    (89, False),
    (986, False),
    (145, False),
    (409, True),
    (642, False),
    (819, False),
    (930, False),
    (506, False),
    (555, False),
    (471, False),
    (668, False),
    (242, False),
    (973, True),
]

SPEED = []
