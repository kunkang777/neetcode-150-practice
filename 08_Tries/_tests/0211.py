# More tests for 211. Design Add and Search Words Data Structure
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    (['WordDictionary', 'search', 'search'], [[], ['a'], ['.']], [None, False, False]),
    (['WordDictionary', 'addWord', 'addWord', 'search', 'search', 'search', 'search', 'search', 'search'], [[], ['a'], ['a'], ['.'], ['a'], ['aa'], ['a'], ['.a'], ['a.']], [None, None, None, True, True, False, True, False, False]),
    (['WordDictionary', 'addWord', 'search', 'search', 'search'], [[], ['abc'], ['ab'], ['a..'], ['..']], [None, None, False, True, False]),
    (['WordDictionary', 'addWord', 'addWord', 'addWord', 'addWord', 'search', 'search', 'addWord', 'search', 'search', 'search', 'search'], [[], ['at'], ['and'], ['an'], ['add'], ['a'], ['.at'], ['bat'], ['.at'], ['an.'], ['a.d.'], ['b.']], [None, None, None, None, None, False, False, None, True, True, False, False]),
    (['WordDictionary', 'search', 'addWord', 'search', 'search', 'search', 'search', 'search', 'search', 'search', 'addWord', 'search'], [[], ['a'], ['bbb'], ['.b'], ['..'], ['.bb'], ['a..b'], ['..'], ['a.aa'], ['.a'], ['bbbb'], ['a..']], [None, False, None, False, False, True, False, False, False, False, None, False]),
    (['WordDictionary', 'search', 'search', 'addWord', 'search', 'search', 'addWord', 'search', 'search'], [[], ['.a.'], ['bba'], ['b'], ['.'], ['b.'], ['aba'], ['b.'], ['a.']], [None, False, False, None, True, False, None, False, False]),
    (['WordDictionary', 'addWord', 'addWord', 'addWord', 'addWord'], [[], ['aba'], ['ba'], ['ab'], ['aaba']], [None, None, None, None, None]),
    (['WordDictionary', 'search', 'search', 'addWord', 'search', 'addWord', 'search'], [[], ['b'], ['b'], ['b'], ['..'], ['b'], ['.b']], [None, False, False, None, False, None, False]),
    (['WordDictionary', 'search', 'addWord', 'addWord'], [[], ['.bb'], ['a'], ['abbb']], [None, False, None, None]),
    (['WordDictionary', 'search', 'search', 'addWord', 'addWord', 'addWord', 'addWord', 'addWord', 'addWord', 'search'], [[], ['aaba'], ['..'], ['aa'], ['b'], ['b'], ['b'], ['a'], ['ab'], ['..a']], [None, False, False, None, None, None, None, None, None, False]),
    (['WordDictionary', 'search', 'addWord', 'addWord', 'search', 'search', 'search', 'addWord', 'search', 'addWord'], [[], ['ba'], ['ab'], ['aba'], ['..'], ['b..'], ['..a'], ['baaa'], ['.aba'], ['a']], [None, False, None, None, True, False, True, None, False, None]),
    (['WordDictionary', 'search', 'search', 'addWord', 'search', 'search', 'addWord', 'addWord', 'search', 'addWord'], [[], ['ba.'], ['b..'], ['aa'], ['ba.'], ['ba.a'], ['aab'], ['b'], ['b.'], ['a']], [None, False, False, None, False, False, None, None, False, None]),
    (['WordDictionary', 'search', 'addWord', 'addWord', 'search', 'search', 'search', 'search', 'search', 'addWord', 'addWord'], [[], ['.a'], ['aaab'], ['a'], ['..'], ['baba'], ['bb'], ['baa'], ['babb'], ['aa'], ['b']], [None, False, None, None, False, False, False, False, False, None, None]),
    (['WordDictionary', 'addWord', 'addWord', 'search', 'search', 'search', 'addWord', 'addWord', 'addWord', 'addWord'], [[], ['baab'], ['b'], ['.'], ['abaa'], ['aab'], ['bbbb'], ['a'], ['abab'], ['aaa']], [None, None, None, True, False, False, None, None, None, None]),
    (['WordDictionary', 'search', 'addWord', 'search', 'addWord', 'addWord', 'addWord', 'search'], [[], ['..'], ['baab'], ['ba'], ['b'], ['aaab'], ['abb'], ['.a.']], [None, False, None, False, None, None, None, False]),
    (['WordDictionary', 'search', 'search', 'search', 'search', 'addWord', 'addWord', 'addWord', 'search', 'search'], [[], ['ab.'], ['.baa'], ['.a'], ['b..b'], ['bb'], ['b'], ['baaa'], ['a.aa'], ['b']], [None, False, False, False, False, None, None, None, False, True]),
    (['WordDictionary', 'search', 'search', 'search', 'addWord', 'addWord', 'search', 'addWord', 'search', 'search', 'search'], [[], ['bb.a'], ['bba.'], ['..'], ['ab'], ['b'], ['.b.'], ['aab'], ['abba'], ['.baa'], ['b.']], [None, False, False, False, None, None, False, None, False, False, False]),
    (['WordDictionary', 'addWord', 'addWord', 'search'], [[], ['baba'], ['abb'], ['..a']], [None, None, None, False]),
    (['WordDictionary', 'search', 'addWord', 'addWord', 'addWord', 'addWord', 'search', 'addWord', 'addWord'], [[], ['.a'], ['bb'], ['aab'], ['bbb'], ['aaa'], ['.'], ['bbb'], ['bbab']], [None, False, None, None, None, None, False, None, None]),
    (['WordDictionary', 'search', 'search', 'search', 'addWord', 'search', 'search', 'addWord', 'search'], [[], ['aaab'], ['aab'], ['.b.'], ['ab'], ['.a'], ['..'], ['aaa'], ['..a']], [None, False, False, False, None, False, True, None, True]),
    (['WordDictionary', 'addWord', 'search', 'addWord', 'search'], [[], ['b'], ['bab'], ['b'], ['b..b']], [None, None, False, None, False]),
    (['WordDictionary', 'search', 'addWord', 'addWord', 'addWord', 'search', 'search'], [[], ['.'], ['aab'], ['ba'], ['aab'], ['a.'], ['baab']], [None, False, None, None, None, False, False]),
    (['WordDictionary', 'addWord', 'addWord', 'addWord', 'search', 'addWord', 'addWord', 'search', 'search'], [[], ['aba'], ['abb'], ['a'], ['.bb'], ['bbab'], ['a'], ['b'], ['.']], [None, None, None, None, True, None, None, False, True]),
    (['WordDictionary', 'search', 'addWord', 'search'], [[], ['.a.'], ['baa'], ['..']], [None, False, None, False]),
    (['WordDictionary', 'search', 'search', 'search', 'addWord', 'addWord'], [[], ['.'], ['ab.a'], ['bba'], ['aaa'], ['aba']], [None, False, False, False, None, None]),
    (['WordDictionary', 'addWord', 'search', 'addWord', 'addWord', 'addWord', 'addWord', 'search'], [[], ['abba'], ['b'], ['ba'], ['baaa'], ['b'], ['a'], ['a.a.']], [None, None, False, None, None, None, None, False]),
]

SPEED = []
