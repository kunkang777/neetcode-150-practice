# More tests for 763. Partition Labels
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    ('a', [1]),
    ('aa', [2]),
    ('ab', [1, 1]),
    ('aba', [3]),
    ('eaaaabaaec', [9, 1]),
    ('qiejxqfnqceocmy', [13, 1, 1]),
    ('caedbdedda', [1, 9]),
    ('abab', [4]),
    ('abcabc', [6]),
    ('aabbcc', [2, 2, 2]),
    ('dccccbaabe', [1, 4, 4, 1]),
    ('dbccbdefhe', [6, 4]),
    ('gdf', [1, 1, 1]),
    ('abacabac', [8]),
    ('caccc', [5]),
    ('ddcca', [2, 2, 1]),
    ('cabbd', [1, 1, 2, 1]),
    ('acccbcabbbaa', [12]),
    ('bccaccaacac', [1, 10]),
    ('edfdccdf', [1, 7]),
    ('bcbcdda', [4, 2, 1]),
    ('cbcdcaddd', [9]),
    ('bbbbeadacbb', [11]),
    ('cacbcad', [6, 1]),
    ('g', [1]),
    ('fhadbdeh', [1, 7]),
]

# Large inputs that catch slow answers: (inputs, expected answer).
SPEED = [
    (lambda: ('a' * 250 + 'b' * 250,),
     lambda: [250, 250]),
]
