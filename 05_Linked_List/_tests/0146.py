# More tests for 146. Lru Cache
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    (['LRUCache', 'get'], [[1], [0]], [None, -1]),
    (['LRUCache', 'put', 'get', 'put', 'get', 'get'], [[1], [2, 1], [2], [3, 2], [2], [3]], [None, None, 1, None, -1, 2]),
    (['LRUCache', 'put', 'put', 'put', 'put', 'get', 'get'], [[2], [2, 1], [1, 1], [2, 3], [4, 1], [1], [2]], [None, None, None, None, None, -1, 3]),
    (['LRUCache', 'put', 'get'], [[1], [0, 0], [0]], [None, None, 0]),
    (['LRUCache', 'put', 'put', 'get', 'put', 'get', 'get'], [[2], [1, 0], [2, 2], [1], [3, 3], [2], [1]], [None, None, None, 0, None, -1, 0]),
    (['LRUCache', 'get', 'get', 'put', 'put', 'put', 'get', 'get', 'put'], [[1], [3], [4], [0, 3], [1, 7], [2, 7], [4], [2], [4, 4]], [None, -1, -1, None, None, None, -1, 7, None]),
    (['LRUCache', 'get', 'put', 'get', 'put', 'get', 'get', 'put', 'put', 'get', 'get', 'put', 'get', 'put', 'put'], [[1], [0], [4, 7], [4], [0, 2], [0], [2], [0, 6], [3, 5], [4], [4], [3, 1], [4], [0, 5], [3, 6]], [None, -1, None, 7, None, 2, -1, None, None, -1, -1, None, -1, None, None]),
    (['LRUCache', 'get', 'put', 'put', 'get', 'get', 'get', 'put', 'put', 'get', 'get', 'put', 'get', 'get'], [[2], [0], [0, 4], [2, 1], [0], [2], [3], [1, 1], [0, 4], [0], [4], [0, 8], [3], [3]], [None, -1, None, None, 4, 1, -1, None, None, 4, -1, None, -1, -1]),
    (['LRUCache', 'put', 'get', 'put', 'get', 'put', 'put', 'get', 'get', 'get', 'get', 'put', 'put', 'put'], [[3], [3, 1], [3], [1, 7], [0], [4, 4], [0, 3], [1], [0], [0], [2], [0, 2], [3, 6], [4, 7]], [None, None, 1, None, -1, None, None, 7, 3, 3, -1, None, None, None]),
    (['LRUCache', 'put', 'put', 'put', 'put', 'put'], [[3], [1, 5], [1, 4], [3, 7], [3, 1], [3, 7]], [None, None, None, None, None, None]),
    (['LRUCache', 'put', 'get', 'put', 'put', 'get', 'get', 'put', 'get', 'get', 'put', 'put', 'put', 'put'], [[2], [2, 5], [3], [1, 8], [4, 7], [0], [3], [1, 7], [2], [3], [0, 5], [4, 3], [4, 4], [4, 9]], [None, None, -1, None, None, -1, -1, None, -1, -1, None, None, None, None]),
    (['LRUCache', 'put', 'get', 'get', 'put', 'get', 'put', 'put', 'get', 'put'], [[1], [2, 8], [1], [0], [1, 6], [2], [2, 1], [2, 5], [1], [3, 8]], [None, None, -1, -1, None, -1, None, None, -1, None]),
    (['LRUCache', 'get', 'put', 'put', 'put', 'get', 'put', 'put'], [[3], [1], [1, 8], [2, 2], [1, 6], [1], [3, 2], [3, 4]], [None, -1, None, None, None, 6, None, None]),
    (['LRUCache', 'put', 'put', 'put', 'put', 'get', 'put', 'put', 'put'], [[2], [0, 9], [3, 0], [3, 8], [2, 2], [0], [3, 0], [2, 3], [2, 2]], [None, None, None, None, None, -1, None, None, None]),
    (['LRUCache', 'get', 'get', 'put', 'get'], [[3], [0], [0], [0, 2], [0]], [None, -1, -1, None, 2]),
    (['LRUCache', 'get', 'get', 'put', 'get', 'put', 'put', 'put'], [[2], [4], [0], [4, 4], [2], [1, 2], [1, 7], [2, 8]], [None, -1, -1, None, -1, None, None, None]),
    (['LRUCache', 'get', 'get', 'put', 'get', 'put', 'put', 'get', 'put', 'get'], [[3], [1], [4], [3, 2], [1], [1, 2], [0, 4], [3], [2, 6], [3]], [None, -1, -1, None, -1, None, None, 2, None, 2]),
    (['LRUCache', 'put', 'get', 'get', 'put', 'get', 'put', 'put', 'get'], [[1], [1, 4], [0], [2], [0, 5], [2], [4, 6], [1, 0], [3]], [None, None, -1, -1, None, -1, None, None, -1]),
    (['LRUCache', 'get', 'put', 'put', 'get', 'get', 'get', 'put', 'put', 'put', 'put'], [[3], [0], [2, 6], [0, 0], [4], [3], [3], [1, 6], [3, 1], [3, 9], [1, 3]], [None, -1, None, None, -1, -1, -1, None, None, None, None]),
    (['LRUCache', 'get', 'put', 'get', 'get', 'put'], [[1], [0], [2, 7], [3], [1], [0, 0]], [None, -1, None, -1, -1, None]),
    (['LRUCache', 'put', 'get', 'get', 'put', 'get'], [[2], [4, 6], [0], [2], [1, 5], [3]], [None, None, -1, -1, None, -1]),
    (['LRUCache', 'put', 'put', 'get', 'get', 'get', 'put', 'put'], [[1], [2, 4], [2, 3], [4], [0], [4], [0, 8], [4, 4]], [None, None, None, -1, -1, -1, None, None]),
    (['LRUCache', 'put', 'put', 'get', 'get', 'put', 'put', 'put'], [[3], [0, 4], [1, 4], [3], [3], [2, 8], [2, 6], [4, 1]], [None, None, None, -1, -1, None, None, None]),
    (['LRUCache', 'get', 'get', 'get', 'get', 'put', 'put', 'put'], [[3], [2], [2], [3], [2], [4, 3], [0, 9], [2, 9]], [None, -1, -1, -1, -1, None, None, None]),
    (['LRUCache', 'get', 'get', 'put', 'get'], [[2], [3], [3], [1, 8], [0]], [None, -1, -1, None, -1]),
    (['LRUCache', 'put', 'get', 'put', 'get', 'put', 'put', 'get', 'put', 'put', 'put', 'get', 'get', 'put'], [[3], [2, 8], [3], [3, 6], [2], [0, 6], [0, 0], [3], [2, 3], [4, 3], [0, 8], [3], [2], [4, 6]], [None, None, -1, None, 8, None, None, 6, None, None, None, -1, 3, None]),
]

# Large inputs that catch slow answers: (inputs, expected answer).
SPEED = [
    (lambda: (['LRUCache'] + ['put'] * 20000 + ['get'] * 3001, [[3000]] + [[i % 10001, i] for i in range(20000)] + [[i % 10001] for i in range(16999, 20000)]),
     lambda: [None] * 20001 + [-1] + list(range(17000, 20000))),
]
