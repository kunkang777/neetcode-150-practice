# More tests for 5. Longest Palindromic Substring
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    ('ac', 1),
    ('bb', 2),
    ('aaaa', 4),
    ('abcba', 5),
    ('abb', 2),
    ('aacabdkacaa', 3),
    ('ccc', 3),
    ('abcda', 1),
    ('xabbay', 4),
    ('1221', 4),
    ('aba1', 3),
    ('bananas', 5),
    ('c', 1),
    ('aa', 2),
    ('aabbba', 5),
    ('bbaba', 3),
    ('aaabbbabaa', 5),
    ('b', 1),
    ('aaaaaabaa', 6),
    ('baaaaaaa', 7),
    ('bbaabaaba', 7),
    ('baaa', 3),
    ('abaaaabaab', 8),
    ('aaaaaa', 6),
    ('acacabccac', 5),
    ('baccaccc', 5),
]

# Large inputs that catch slow answers: (inputs, expected answer).
SPEED = [
    (lambda: ('a' * 1000,),
     lambda: 1000),
    (lambda: ('ab' * 250 + 'c' * 500,),
     lambda: 500),
]
