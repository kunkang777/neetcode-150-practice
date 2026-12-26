# More tests for 125. Valid Palindrome
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    ('.,', True),
    ('a.', True),
    ('ab', False),
    ('a', True),
    ('Aa', True),
    ('ab_a', True),
    ('1a1', True),
    ("No 'x' in Nixon", True),
    ('a,,b', False),
    (',a', True),
    ('Zz,', True),
    ('9,8', False),
    ('B.', True),
    ('BA', False),
    ('ba 1BAb', False),
    (' B,1,,1', False),
    ('b,', True),
    (',1Aaaa.,1', True),
    ('b.', True),
    ('A. a,B,a', False),
    (' B.a.1AA', False),
    (',bB11 abb', False),
    ('A1,1.1', False),
    ('.A.1AaB', False),
    (' bB', True),
    ('1,, 1,', True),
]

# Large inputs that catch slow answers: (inputs, expected answer).
SPEED = [
    (lambda: ('a' * 499 + 'bc' + 'a' * 499,),
     lambda: False),
]
