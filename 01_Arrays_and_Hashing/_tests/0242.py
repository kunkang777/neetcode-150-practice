# More tests for 242. Valid Anagram
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    ('a', 'a', True),
    ('a', 'b', False),
    ('ab', 'ba', True),
    ('aacc', 'ccac', False),
    ('aab', 'abb', False),
    ('abc', 'ab', False),
    ('ab', 'abc', False),
    ('aa', 'a', False),
    ('zz', 'zz', True),
    ('bcaaa', 'cbbaa', False),
    ('ac', 'cc', False),
    ('b', 'ba', False),
    ('b', 'b', True),
    ('bccc', 'cccb', True),
    ('baccb', 'bcbca', True),
    ('aabaa', 'acaaa', False),
    ('aba', 'baa', True),
    ('bccaaa', 'aacabc', True),
    ('ac', 'ac', True),
    ('bacb', 'abbc', True),
    ('cccbab', 'caccbb', True),
    ('bac', 'bac', True),
    ('aaabccb', 'bbacacbc', False),
    ('ccccc', 'bcccc', False),
    ('cc', 'ac', False),
    ('abcacc', 'acbcca', True),
]

# Large inputs that catch slow answers: (inputs, expected answer).
SPEED = [
    (lambda: ('ab' * 25000, 'ba' * 25000),
     lambda: True),
    (lambda: ('a' * 49999 + 'b', 'a' * 50000),
     lambda: False),
]
