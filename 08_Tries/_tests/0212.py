# More tests for 212. Word Search II
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    ([['a']], ['b'], []),
    ([['a']], ['aa'], []),
    ([['a', 'a']], ['aaa'], []),
    ([['a', 'a']], ['a'], ['a']),
    ([['a', 'b'], ['c', 'd']], ['acdb', 'abcd', 'ab', 'ba'], ['ab', 'acdb', 'ba']),
    ([['a', 'b'], ['a', 'a']], ['aba', 'baa', 'bab', 'aaab', 'aaa', 'aaaa', 'aaba'], ['aaba', 'aba', 'baa', 'aaab', 'aaa']),
    ([['a', 'b', 'c'], ['a', 'e', 'd'], ['a', 'f', 'g']], ['abcdefg', 'gfedcbaaa', 'eaabcdgfa', 'befa', 'dgc', 'ade'], ['eaabcdgfa', 'abcdefg', 'befa', 'gfedcbaaa']),
    ([['a', 'b']], ['ab', 'abb'], ['ab']),
    ([['c', 'a', 'b'], ['b', 'a', 'b']], ['abba', 'ba', 'bbb', 'cacac'], ['abba', 'ba']),
    ([['c', 'c', 'a', 'b'], ['a', 'b', 'c', 'a'], ['c', 'b', 'b', 'b']], ['aa', 'ca'], ['ca']),
    ([['c', 'c', 'c'], ['a', 'c', 'a'], ['c', 'c', 'c']], ['c', 'cacc', 'ccccc'], ['cacc', 'c', 'ccccc']),
    ([['b']], ['b'], ['b']),
    ([['c'], ['c']], ['cc', 'ccc', 'ccccc'], ['cc']),
    ([['b', 'b', 'c', 'b']], ['abcc', 'b', 'bbab', 'bc', 'cbb'], ['cbb', 'b', 'bc']),
    ([['b', 'a'], ['c', 'a']], ['abcaa', 'acb', 'acba', 'c', 'ca', 'cbcc'], ['acb', 'c', 'acba', 'ca']),
    ([['c', 'b', 'c'], ['c', 'a', 'a']], ['accba', 'c', 'cb'], ['c', 'cb']),
    ([['a', 'b', 'a'], ['a', 'b', 'b'], ['c', 'a', 'a']], ['b'], ['b']),
    ([['c'], ['b']], ['bc'], ['bc']),
    ([['b', 'a', 'c'], ['b', 'b', 'a']], ['acaba', 'bbba', 'cab'], ['cab', 'bbba']),
    ([['b', 'b'], ['b', 'b']], ['acbb', 'bbb', 'bbbb'], ['bbbb', 'bbb']),
    ([['a'], ['b'], ['c']], ['abc'], ['abc']),
    ([['b', 'a', 'c']], ['bac', 'caba'], ['bac']),
    ([['a'], ['c'], ['c']], ['ac', 'acc'], ['acc', 'ac']),
    ([['c', 'a', 'c', 'c']], ['bbba', 'c', 'ca', 'ccac'], ['ccac', 'c', 'ca']),
    ([['b', 'a'], ['a', 'a'], ['c', 'b']], ['aa', 'bab', 'cab'], ['aa', 'cab']),
    ([['c', 'c', 'b', 'c']], ['acaa', 'c', 'cbcbc', 'cbcc', 'ccc'], ['c', 'cbcc']),
]

SPEED = []
