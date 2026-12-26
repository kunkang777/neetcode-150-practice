# More tests for 10. Regular Expression Matching
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    ('ab', '.*c', False),
    ('a', 'ab*', True),
    ('bbbba', '.*a*a', True),
    ('aaa', 'a*a', True),
    ('aaa', 'ab*a*c*a', True),
    ('a', '.*..a*', False),
    ('ab', '.*..', True),
    ('abcd', 'd*', False),
    ('mississippi', 'mis*is*ip*.', True),
    ('a', '.', True),
    ('ab', 'a', False),
    ('a', 'ab', False),
    ('aaa', 'aaaa', False),
    ('aab', 'b.*', False),
    ('abc', 'a.c', True),
    ('b', 'a*b', True),
    ('a', 'a*a*', True),
    ('ab', 'a*', False),
    ('ba', '.*a', True),
    ('abb', 'a*a.b', True),
    ('a', 'b', False),
    ('baaab', 'a*a*b*b*.aab*', True),
    ('abab', 'b*a*b*.b*', True),
    ('b', 'b', True),
    ('bb', 'b.', True),
    ('baab', 'ba*aa*b*b', True),
]

# Large inputs that catch slow answers: (inputs, expected answer).
SPEED = [
    (lambda: ('a' * 19 + 'b', 'a*' * 10),
     lambda: False),
]
