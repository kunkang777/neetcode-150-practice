# More tests for 139. Word Break
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    ('a', ['b'], False),
    ('aaaaaaa', ['aaaa', 'aaa'], True),
    ('cars', ['car', 'ca', 'rs'], True),
    ('bb', ['a', 'b', 'bbb', 'bbbb'], True),
    ('ab', ['a'], False),
    ('ab', ['b'], False),
    ('abcd', ['a', 'abc', 'b', 'cd'], True),
    ('aaab', ['a', 'aa'], False),
    ('abab', ['ab'], True),
    ('dogs', ['dog', 's', 'gs'], True),
    ('goalspecial', ['go', 'goal', 'goals', 'special'], True),
    ('abaaaa', ['aaa'], False),
    ('bbabb', ['aa'], False),
    ('bbbbbbab', ['b'], False),
    ('b', ['aa', 'aba'], False),
    ('bbbbaba', ['aba', 'bba'], False),
    ('aabbaaa', ['bab'], False),
    ('b', ['aab', 'ab'], False),
    ('babb', ['bab'], False),
    ('abb', ['b'], False),
    ('ba', ['b'], False),
    ('ab', ['aab', 'aba', 'bb'], False),
    ('aaababa', ['a', 'aa'], False),
    ('abbabb', ['bb'], False),
    ('aabbba', ['b', 'bab'], False),
    ('bbbbaaab', ['ab', 'baa', 'bba'], False),
]

# Large inputs that catch slow answers: (inputs, expected answer).
SPEED = [
    (lambda: ('a' * 150 + 'b', ['a', 'aa', 'aaa', 'aaaa']),
     lambda: False),
]
