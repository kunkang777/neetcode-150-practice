# More tests for 981. Time Based Key Value Store
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    (['TimeMap', 'get'], [[], ['a', 1]], [None, '']),
    (['TimeMap', 'set', 'get', 'get', 'get'], [[], ['a', 'x', 5], ['a', 4], ['a', 5], ['b', 5]], [None, None, '', 'x', '']),
    (['TimeMap', 'set', 'set', 'get', 'get', 'get', 'get', 'get'], [[], ['love', 'high', 10], ['love', 'low', 20], ['love', 5], ['love', 10], ['love', 15], ['love', 20], ['love', 25]], [None, None, None, '', 'high', 'high', 'low', 'low']),
    (['TimeMap', 'set', 'get'], [[], ['a', 'z', 0], ['a', 0]], [None, None, 'z']),
    (['TimeMap', 'get', 'set', 'set', 'get', 'get', 'set', 'set', 'get', 'set', 'get'], [[], ['yy', 2], ['x', 'bb', 2], ['y', 'ab', 4], ['y', 5], ['y', 0], ['x', 'aa', 6], ['yy', 'aa', 9], ['y', 12], ['y', 'bb', 13], ['y', 0]], [None, '', None, None, 'ab', '', None, None, 'ab', None, '']),
    (['TimeMap', 'get', 'set', 'set', 'get', 'get'], [[], ['y', 3], ['x', 'ba', 2], ['x', 'ba', 6], ['yy', 4], ['yy', 7]], [None, '', None, None, '', '']),
    (['TimeMap', 'get', 'set', 'set', 'set', 'get', 'set', 'set', 'set', 'get', 'get', 'get'], [[], ['x', 3], ['x', 'aa', 3], ['y', 'aa', 5], ['x', 'aa', 7], ['x', 10], ['x', 'ba', 9], ['x', 'bb', 12], ['x', 'bb', 15], ['x', 10], ['yy', 13], ['y', 3]], [None, '', None, None, None, 'aa', None, None, None, 'ba', '', '']),
    (['TimeMap', 'set', 'set', 'set', 'set', 'set', 'set', 'set', 'set'], [[], ['yy', 'bb', 4], ['yy', 'bb', 7], ['x', 'aa', 11], ['yy', 'aa', 13], ['yy', 'aa', 16], ['x', 'aa', 19], ['y', 'ba', 21], ['x', 'bb', 22]], [None, None, None, None, None, None, None, None, None]),
    (['TimeMap', 'get', 'get', 'set', 'get', 'get', 'get', 'set'], [[], ['yy', 1], ['yy', 0], ['y', 'ab', 4], ['x', 0], ['y', 7], ['x', 2], ['y', 'aa', 5]], [None, '', '', None, '', 'ab', '', None]),
    (['TimeMap', 'set', 'set', 'set', 'set', 'set', 'get', 'get'], [[], ['y', 'ba', 3], ['x', 'ab', 5], ['yy', 'ab', 6], ['x', 'bb', 10], ['yy', 'ab', 14], ['x', 0], ['yy', 9]], [None, None, None, None, None, None, '', 'ab']),
    (['TimeMap', 'set', 'get', 'set', 'get'], [[], ['y', 'aa', 4], ['yy', 0], ['x', 'aa', 7], ['yy', 3]], [None, None, '', None, '']),
    (['TimeMap', 'set', 'get', 'get', 'get', 'set', 'get', 'get', 'set', 'set', 'get', 'get', 'set'], [[], ['y', 'ba', 2], ['y', 2], ['y', 0], ['y', 3], ['y', 'bb', 5], ['y', 4], ['yy', 1], ['x', 'bb', 7], ['y', 'aa', 10], ['x', 11], ['y', 11], ['yy', 'bb', 13]], [None, None, 'ba', '', 'ba', None, 'ba', '', None, None, 'bb', 'aa', None]),
    (['TimeMap', 'get', 'get', 'set', 'set', 'get', 'get', 'get', 'get', 'set'], [[], ['y', 2], ['x', 3], ['yy', 'ab', 1], ['y', 'ba', 3], ['y', 4], ['y', 3], ['y', 2], ['x', 4], ['yy', 'ba', 5]], [None, '', '', None, None, 'ba', 'ba', '', '', None]),
    (['TimeMap', 'set', 'get', 'get', 'get', 'get', 'set', 'get'], [[], ['y', 'bb', 1], ['y', 2], ['y', 1], ['yy', 1], ['y', 1], ['y', 'bb', 4], ['x', 1]], [None, None, 'bb', 'bb', '', 'bb', None, '']),
    (['TimeMap', 'get', 'get', 'set', 'get', 'get', 'get', 'get', 'get', 'get', 'set', 'get', 'get'], [[], ['yy', 3], ['yy', 0], ['x', 'ba', 2], ['y', 5], ['yy', 4], ['y', 5], ['x', 1], ['y', 5], ['yy', 3], ['y', 'bb', 6], ['yy', 1], ['y', 2]], [None, '', '', None, '', '', '', '', '', '', None, '', '']),
    (['TimeMap', 'get', 'set', 'get', 'get', 'get', 'get', 'set', 'get', 'get', 'set', 'get'], [[], ['x', 3], ['yy', 'ab', 2], ['y', 5], ['y', 0], ['yy', 3], ['yy', 0], ['yy', 'ab', 5], ['yy', 7], ['yy', 6], ['y', 'ab', 7], ['y', 5]], [None, '', None, '', '', 'ab', '', None, 'ab', 'ab', None, '']),
    (['TimeMap', 'set', 'get', 'get', 'get', 'get', 'get', 'get', 'set'], [[], ['yy', 'bb', 2], ['yy', 0], ['x', 5], ['y', 4], ['yy', 5], ['yy', 2], ['y', 0], ['y', 'ab', 6]], [None, None, '', '', '', 'bb', 'bb', '', None]),
    (['TimeMap', 'set', 'set', 'set', 'get', 'set', 'get', 'get', 'set', 'set'], [[], ['x', 'bb', 4], ['x', 'ab', 6], ['y', 'ba', 7], ['x', 5], ['yy', 'aa', 8], ['y', 0], ['x', 5], ['x', 'ab', 10], ['yy', 'ab', 11]], [None, None, None, None, 'bb', None, '', 'bb', None, None]),
    (['TimeMap', 'set', 'set', 'set', 'set', 'get', 'get', 'set', 'get', 'set', 'set'], [[], ['yy', 'bb', 1], ['x', 'aa', 3], ['y', 'ba', 6], ['x', 'ab', 7], ['y', 4], ['yy', 8], ['y', 'bb', 8], ['y', 10], ['y', 'ab', 12], ['x', 'bb', 14]], [None, None, None, None, None, '', 'bb', None, 'bb', None, None]),
    (['TimeMap', 'set', 'set', 'set', 'set', 'set', 'set', 'set', 'get', 'set', 'set', 'get'], [[], ['yy', 'ab', 3], ['x', 'aa', 5], ['y', 'bb', 9], ['yy', 'ba', 11], ['y', 'bb', 13], ['y', 'aa', 15], ['y', 'bb', 19], ['yy', 12], ['yy', 'aa', 22], ['yy', 'aa', 23], ['y', 17]], [None, None, None, None, None, None, None, None, 'ba', None, None, 'aa']),
    (['TimeMap', 'get', 'get', 'set', 'set', 'set', 'get', 'set', 'set', 'set', 'get'], [[], ['y', 0], ['y', 3], ['y', 'ba', 4], ['yy', 'bb', 7], ['yy', 'bb', 9], ['yy', 12], ['y', 'bb', 11], ['yy', 'aa', 15], ['y', 'aa', 17], ['yy', 7]], [None, '', '', None, None, None, 'bb', None, None, None, 'bb']),
    (['TimeMap', 'get', 'set', 'set', 'get', 'get', 'set', 'get', 'set'], [[], ['y', 1], ['yy', 'bb', 1], ['y', 'ba', 3], ['y', 0], ['x', 6], ['yy', 'bb', 6], ['y', 6], ['y', 'aa', 10]], [None, '', None, None, '', '', None, 'ba', None]),
    (['TimeMap', 'set', 'set', 'set', 'set', 'set', 'get', 'set', 'get', 'set'], [[], ['y', 'ab', 2], ['yy', 'aa', 4], ['yy', 'aa', 5], ['y', 'aa', 9], ['x', 'aa', 13], ['y', 16], ['yy', 'ba', 16], ['x', 6], ['y', 'bb', 19]], [None, None, None, None, None, None, 'aa', None, '', None]),
    (['TimeMap', 'set', 'get', 'set', 'get', 'get', 'set', 'get', 'set', 'get'], [[], ['yy', 'ab', 3], ['x', 6], ['y', 'aa', 6], ['x', 7], ['y', 5], ['y', 'ab', 7], ['y', 8], ['y', 'aa', 11], ['yy', 12]], [None, None, '', None, '', '', None, 'ab', None, 'ab']),
    (['TimeMap', 'set', 'set', 'set', 'get', 'get'], [[], ['y', 'ab', 4], ['x', 'bb', 6], ['yy', 'ba', 9], ['y', 4], ['x', 9]], [None, None, None, None, 'ab', 'bb']),
    (['TimeMap', 'set', 'get', 'get', 'get', 'set', 'get', 'set', 'set', 'get', 'get'], [[], ['x', 'ab', 2], ['y', 2], ['y', 1], ['x', 0], ['y', 'ab', 3], ['y', 6], ['y', 'ba', 5], ['y', 'ba', 8], ['y', 4], ['y', 7]], [None, None, '', '', '', None, 'ab', None, None, 'ab', 'ba']),
]

# Large inputs that catch slow answers: (inputs, expected answer).
SPEED = [
    (lambda: (['TimeMap'] + ['set'] * 50000 + ['get'] * 50000, [[]] + [['k', 'v', i + 1] for i in range(50000)] + [['k', i + 1] for i in range(50000)]),
     lambda: [None] * 50001 + ['v'] * 50000),
]
