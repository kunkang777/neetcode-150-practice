# More tests for 208. Implement Trie Prefix Tree
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    (['Trie', 'search', 'startsWith'], [[], ['a'], ['a']], [None, False, False]),
    (['Trie', 'insert', 'search', 'startsWith', 'startsWith'], [[], ['ab'], ['a'], ['ab'], ['abc']], [None, None, False, True, False]),
    (['Trie', 'insert', 'insert', 'search', 'search', 'startsWith'], [[], ['app'], ['apple'], ['app'], ['appl'], ['appl']], [None, None, None, True, False, True]),
    (['Trie', 'insert', 'search', 'startsWith'], [[], ['hello'], ['ello'], ['ello']], [None, None, False, False]),
    (['Trie', 'search', 'insert', 'startsWith', 'search', 'search', 'search', 'search', 'search', 'startsWith', 'insert', 'search'], [[], ['bbb'], ['abaa'], ['bbaa'], ['aa'], ['aa'], ['baaa'], ['b'], ['ba'], ['a'], ['a'], ['bab']], [None, False, None, False, False, False, False, False, False, True, None, False]),
    (['Trie', 'search', 'insert', 'search', 'insert'], [[], ['aab'], ['aa'], ['ab'], ['ba']], [None, False, None, False, None]),
    (['Trie', 'search', 'insert', 'startsWith', 'startsWith', 'search'], [[], ['ba'], ['bbaa'], ['bb'], ['baa'], ['a']], [None, False, None, True, False, False]),
    (['Trie', 'insert', 'search', 'insert', 'search', 'search', 'startsWith'], [[], ['bbaa'], ['baba'], ['ab'], ['bba'], ['aba'], ['bbb']], [None, None, False, None, False, False, False]),
    (['Trie', 'startsWith', 'search', 'insert', 'insert', 'insert', 'startsWith', 'insert', 'search'], [[], ['ab'], ['abb'], ['ab'], ['bbaa'], ['aa'], ['aab'], ['bbab'], ['b']], [None, False, False, None, None, None, False, None, False]),
    (['Trie', 'startsWith', 'search', 'startsWith', 'insert', 'search', 'startsWith', 'startsWith', 'insert', 'insert', 'startsWith', 'startsWith'], [[], ['bbaa'], ['bbbb'], ['bab'], ['babb'], ['aab'], ['baba'], ['abb'], ['b'], ['a'], ['aa'], ['aa']], [None, False, False, False, None, False, False, False, None, None, False, False]),
    (['Trie', 'startsWith', 'insert', 'startsWith', 'insert', 'search', 'startsWith', 'startsWith', 'insert'], [[], ['aab'], ['a'], ['bb'], ['b'], ['b'], ['bba'], ['a'], ['abba']], [None, False, None, False, None, True, False, True, None]),
    (['Trie', 'startsWith', 'startsWith', 'search', 'startsWith', 'insert', 'startsWith'], [[], ['bbb'], ['aa'], ['b'], ['aab'], ['bbb'], ['b']], [None, False, False, False, False, None, True]),
    (['Trie', 'search', 'insert', 'insert'], [[], ['a'], ['ba'], ['baa']], [None, False, None, None]),
    (['Trie', 'search', 'search', 'search', 'startsWith', 'startsWith'], [[], ['abbb'], ['b'], ['aa'], ['aba'], ['bbba']], [None, False, False, False, False, False]),
    (['Trie', 'startsWith', 'search', 'search', 'search', 'startsWith'], [[], ['bba'], ['aa'], ['bab'], ['aaba'], ['b']], [None, False, False, False, False, False]),
    (['Trie', 'search', 'insert', 'search', 'insert', 'search', 'search', 'insert', 'startsWith'], [[], ['ba'], ['baab'], ['ba'], ['bb'], ['abb'], ['baba'], ['abbb'], ['ba']], [None, False, None, False, None, False, False, None, True]),
    (['Trie', 'insert', 'startsWith', 'startsWith', 'search', 'insert', 'startsWith', 'insert', 'startsWith', 'search', 'startsWith', 'search'], [[], ['b'], ['b'], ['aa'], ['aab'], ['aabb'], ['aaa'], ['b'], ['bab'], ['aab'], ['bbba'], ['aba']], [None, None, True, False, False, None, False, None, False, False, False, False]),
    (['Trie', 'search', 'search', 'search', 'startsWith', 'search'], [[], ['abb'], ['aa'], ['b'], ['bbbb'], ['ab']], [None, False, False, False, False, False]),
    (['Trie', 'search', 'search', 'search', 'startsWith', 'search', 'search', 'search', 'startsWith', 'startsWith'], [[], ['aaba'], ['aba'], ['aab'], ['bbbb'], ['bbba'], ['baab'], ['b'], ['bab'], ['a']], [None, False, False, False, False, False, False, False, False, False]),
    (['Trie', 'insert', 'startsWith', 'search', 'startsWith', 'startsWith', 'search', 'search', 'search', 'startsWith', 'search', 'insert'], [[], ['b'], ['bab'], ['bb'], ['ba'], ['bb'], ['bbab'], ['aab'], ['aaab'], ['a'], ['aa'], ['aa']], [None, None, False, False, False, False, False, False, False, False, False, None]),
    (['Trie', 'insert', 'search', 'startsWith', 'startsWith', 'insert', 'search', 'insert', 'search', 'startsWith'], [[], ['aaaa'], ['aa'], ['aaba'], ['b'], ['a'], ['b'], ['baba'], ['ba'], ['a']], [None, None, False, False, False, None, False, None, False, True]),
    (['Trie', 'search', 'insert', 'search', 'startsWith', 'startsWith', 'startsWith', 'startsWith', 'insert', 'insert', 'startsWith', 'insert'], [[], ['ba'], ['abb'], ['ab'], ['b'], ['abba'], ['ab'], ['bba'], ['a'], ['b'], ['ba'], ['bb']], [None, False, None, False, False, False, True, False, None, None, False, None]),
    (['Trie', 'startsWith', 'startsWith', 'startsWith', 'startsWith', 'startsWith', 'search', 'search', 'search', 'insert', 'search', 'search'], [[], ['a'], ['a'], ['abb'], ['bb'], ['aba'], ['bbab'], ['bba'], ['bba'], ['baa'], ['b'], ['baab']], [None, False, False, False, False, False, False, False, False, None, False, False]),
    (['Trie', 'insert', 'search', 'insert', 'startsWith', 'insert', 'search', 'insert', 'startsWith', 'insert'], [[], ['ab'], ['abab'], ['abab'], ['bbaa'], ['b'], ['baab'], ['a'], ['abb'], ['ba']], [None, None, False, None, False, None, False, None, False, None]),
    (['Trie', 'search', 'startsWith', 'insert', 'startsWith', 'startsWith', 'startsWith', 'search', 'insert', 'startsWith', 'startsWith'], [[], ['aab'], ['aaa'], ['ab'], ['bbaa'], ['abb'], ['bb'], ['b'], ['a'], ['bb'], ['bab']], [None, False, False, None, False, False, False, False, None, False, False]),
    (['Trie', 'startsWith', 'startsWith', 'insert', 'startsWith', 'insert', 'insert', 'startsWith', 'insert', 'search', 'insert', 'search'], [[], ['baa'], ['aba'], ['bbbb'], ['abab'], ['abbb'], ['b'], ['b'], ['b'], ['b'], ['baa'], ['ba']], [None, False, False, None, False, None, None, True, None, True, None, False]),
]

SPEED = []
