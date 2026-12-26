# More tests for 131. Palindrome Partitioning
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    ('ab', [['a', 'b']]),
    ('aa', [['a', 'a'], ['aa']]),
    ('aaa', [['a', 'a', 'a'], ['a', 'aa'], ['aa', 'a'], ['aaa']]),
    ('abba', [['a', 'b', 'b', 'a'], ['a', 'bb', 'a'], ['abba']]),
    ('abc', [['a', 'b', 'c']]),
    ('abab', [['a', 'b', 'a', 'b'], ['a', 'bab'], ['aba', 'b']]),
    ('racecar', [['r', 'a', 'c', 'e', 'c', 'a', 'r'], ['r', 'a', 'cec', 'a', 'r'], ['r', 'aceca', 'r'], ['racecar']]),
    ('bbab', [['b', 'b', 'a', 'b'], ['b', 'bab'], ['bb', 'a', 'b']]),
    ('ababbb', [['a', 'b', 'a', 'b', 'b', 'b'], ['a', 'b', 'a', 'b', 'bb'], ['a', 'b', 'a', 'bb', 'b'], ['a', 'b', 'a', 'bbb'], ['a', 'bab', 'b', 'b'], ['a', 'bab', 'bb'], ['aba', 'b', 'b', 'b'], ['aba', 'b', 'bb'], ['aba', 'bb', 'b'], ['aba', 'bbb']]),
    ('babaa', [['b', 'a', 'b', 'a', 'a'], ['b', 'a', 'b', 'aa'], ['b', 'aba', 'a'], ['bab', 'a', 'a'], ['bab', 'aa']]),
    ('baa', [['b', 'a', 'a'], ['b', 'aa']]),
    ('b', [['b']]),
    ('aabba', [['a', 'a', 'b', 'b', 'a'], ['a', 'a', 'bb', 'a'], ['a', 'abba'], ['aa', 'b', 'b', 'a'], ['aa', 'bb', 'a']]),
    ('bbccba', [['b', 'b', 'c', 'c', 'b', 'a'], ['b', 'b', 'cc', 'b', 'a'], ['b', 'bccb', 'a'], ['bb', 'c', 'c', 'b', 'a'], ['bb', 'cc', 'b', 'a']]),
    ('bab', [['b', 'a', 'b'], ['bab']]),
    ('aaaab', [['a', 'a', 'a', 'a', 'b'], ['a', 'a', 'aa', 'b'], ['a', 'aa', 'a', 'b'], ['a', 'aaa', 'b'], ['aa', 'a', 'a', 'b'], ['aa', 'aa', 'b'], ['aaa', 'a', 'b'], ['aaaa', 'b']]),
    ('aabc', [['a', 'a', 'b', 'c'], ['aa', 'b', 'c']]),
    ('bbbab', [['b', 'b', 'b', 'a', 'b'], ['b', 'b', 'bab'], ['b', 'bb', 'a', 'b'], ['bb', 'b', 'a', 'b'], ['bb', 'bab'], ['bbb', 'a', 'b']]),
    ('ccbba', [['c', 'c', 'b', 'b', 'a'], ['c', 'c', 'bb', 'a'], ['cc', 'b', 'b', 'a'], ['cc', 'bb', 'a']]),
    ('baaa', [['b', 'a', 'a', 'a'], ['b', 'a', 'aa'], ['b', 'aa', 'a'], ['b', 'aaa']]),
]

SPEED = []
