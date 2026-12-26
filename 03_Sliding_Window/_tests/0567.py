# More tests for 567. Permutation in String
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    ('ab', 'a', False),
    ('adc', 'dcda', True),
    ('hello', 'ooolleoooleh', False),
    ('ab', 'ba', True),
    ('aab', 'abab', True),
    ('abc', 'bbbca', True),
    ('aa', 'aba', False),
    ('a', 'b', False),
    ('abc', 'cccccbabbbaaaa', True),
    ('ab', 'acb', False),
    ('bbbc', 'c', False),
    ('aaa', 'cbcaaab', True),
    ('b', 'abc', True),
    ('bcbc', 'ba', False),
    ('a', 'c', False),
    ('b', 'bbb', True),
    ('ba', 'bbcbbac', True),
    ('cbbb', 'abcc', False),
    ('bb', 'bbcbbcbb', True),
    ('ba', 'baccaccbb', True),
    ('bab', 'ccaccccb', False),
    ('aa', 'caabbbba', True),
    ('caa', 'bbbcb', False),
    ('bcb', 'b', False),
    ('c', 'cb', True),
    ('acbb', 'bcacbba', True),
]

# Large inputs that catch slow answers: (inputs, expected answer).
SPEED = [
    (lambda: ('a' * 4999 + 'b', 'a' * 10000),
     lambda: False),
    (lambda: ('ab' * 2500, 'a' * 5000 + 'ba' * 2500),
     lambda: True),
]
