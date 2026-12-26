# More tests for 17. Letter Combinations of a Phone Number
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    ('3', ['d', 'e', 'f']),
    ('4', ['g', 'h', 'i']),
    ('5', ['j', 'k', 'l']),
    ('6', ['m', 'n', 'o']),
    ('8', ['t', 'u', 'v']),
    ('9', ['w', 'x', 'y', 'z']),
    ('22', ['aa', 'ab', 'ac', 'ba', 'bb', 'bc', 'ca', 'cb', 'cc']),
    ('79', ['qw', 'qx', 'qy', 'qz', 'pw', 'px', 'py', 'pz', 'rw', 'rx', 'ry', 'rz', 'sw', 'sx', 'sy', 'sz']),
    ('234', ['adg', 'adh', 'adi', 'aeg', 'aeh', 'aei', 'afg', 'afh', 'afi', 'bdg', 'bdh', 'bdi', 'beg', 'beh', 'bei', 'bfg', 'bfh', 'bfi', 'cdg', 'cdh', 'cdi', 'ceg', 'ceh', 'cei', 'cfg', 'cfh', 'cfi']),
    ('92', ['wa', 'wb', 'wc', 'xa', 'xb', 'xc', 'ya', 'yb', 'yc', 'za', 'zb', 'zc']),
]

SPEED = []
