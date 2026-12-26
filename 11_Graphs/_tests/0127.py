# More tests for 127. Word Ladder
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    ('hot', 'dog', ['hot', 'dog'], 0),
    ('hot', 'dog', ['hot', 'dog', 'dot'], 3),
    ('a', 'c', ['b'], 0),
    ('ab', 'cd', ['ad', 'cd'], 3),
    ('ab', 'cd', ['cb', 'ad', 'cd'], 3),
    ('hot', 'dot', ['dot'], 2),
    ('ab', 'ba', ['bb', 'aa', 'ba'], 3),
    ('leet', 'code', ['lest', 'leet', 'lose', 'code', 'lode', 'robe', 'lost'], 6),
    ('aaa', 'bbb', ['aab', 'abb', 'bbb', 'aba'], 4),
    ('aa', 'cc', ['cc'], 0),
    ('bab', 'aac', ['ccc', 'cbc', 'bab', 'bca', 'cbb', 'aac', 'abc'], 0),
    ('a', 'd', ['b', 'd', 'a', 'c'], 2),
    ('c', 'b', ['c', 'a', 'b'], 2),
    ('ba', 'ab', ['aa', 'bc', 'ac', 'ab'], 3),
    ('ab', 'cb', ['ac', 'ba', 'ca', 'aa', 'bc', 'cb'], 2),
    ('aa', 'ba', ['ba', 'bb', 'ca', 'ac'], 2),
    ('ac', 'bc', ['ac', 'bc', 'ca', 'ab', 'bb', 'aa'], 2),
    ('aca', 'acc', ['acb', 'abb', 'acc'], 2),
    ('aba', 'bbc', ['cbb', 'bca', 'caa', 'cbc', 'baa', 'ccc'], 0),
    ('bb', 'cb', ['bc', 'aa', 'cc', 'bb', 'cb', 'ab'], 2),
    ('bcb', 'bcc', ['bcc', 'abb', 'ccc', 'caa', 'cbb', 'acb'], 2),
    ('bc', 'ab', ['ab', 'cb', 'bc', 'ca', 'ba'], 5),
    ('bb', 'aa', ['aa', 'ac', 'ab', 'ba'], 3),
    ('bc', 'bb', ['cb', 'bb', 'ba', 'aa', 'ca'], 2),
    ('aba', 'acc', ['cbb', 'acc', 'bba', 'cab', 'bbb', 'cca', 'bab', 'bcb'], 0),
    ('b', 'a', ['a'], 2),
]

SPEED = []
