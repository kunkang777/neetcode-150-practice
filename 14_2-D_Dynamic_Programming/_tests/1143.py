# More tests for 1143. Longest Common Subsequence
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    ('a', 'a', 1),
    ('a', 'b', 0),
    ('abc', 'cba', 1),
    ('bl', 'yby', 1),
    ('aab', 'azb', 2),
    ('ezupkr', 'ubmrapg', 2),
    ('aaa', 'aa', 2),
    ('ab', 'ba', 1),
    ('abcba', 'abcbcba', 5),
    ('bsbininm', 'jmjkbkjkv', 1),
    ('c', 'bac', 1),
    ('accb', 'ac', 2),
    ('cac', 'bb', 0),
    ('bb', 'c', 0),
    ('bac', 'bb', 1),
    ('cbcbccb', 'b', 1),
    ('abac', 'babb', 2),
    ('bcba', 'bba', 3),
    ('cb', 'cbbac', 2),
    ('aabca', 'abbbbca', 4),
    ('acbacab', 'aaaacc', 3),
    ('b', 'bcac', 1),
    ('aacaaa', 'cbcbb', 1),
    ('abcba', 'cc', 1),
    ('bbcbac', 'bccaabc', 4),
    ('bba', 'aabacb', 2),
]

# Large inputs that catch slow answers: (inputs, expected answer).
SPEED = [
    (lambda: ('abc' * 100, 'cab' * 100),
     lambda: 299),
]
