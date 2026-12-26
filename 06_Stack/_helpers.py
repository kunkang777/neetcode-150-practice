"""Shared code for the practice files. You don't need to edit this."""
import bisect, collections, copy, functools, heapq, itertools, math, operator, os, random, re, string, sys, threading, traceback, _thread
from typing import Any, Deque, Dict, List, Optional, Set, Tuple
from collections import ChainMap, Counter, OrderedDict, defaultdict, deque, namedtuple
from heapq import heapify, heappop, heappush, heappushpop, heapreplace, nlargest, nsmallest
from bisect import bisect_left, bisect_right, insort, insort_left, insort_right
from functools import cmp_to_key, lru_cache, partial, reduce, wraps
from itertools import (accumulate, chain, combinations, combinations_with_replacement, count, cycle,
                       dropwhile, groupby, islice, permutations, product, repeat, starmap, takewhile, zip_longest)
from math import ceil, comb, factorial, floor, gcd, hypot, inf, isqrt, log, log2, log10, perm, prod, sqrt
from operator import itemgetter

cache = lru_cache(maxsize=None)


def pairwise(items):
    """Built into Python 3.10+; defined here so older versions have it too."""
    items = list(items)
    return zip(items, items[1:])


try:  # only a few reference solutions need this: pip install sortedcontainers
    from sortedcontainers import SortedDict, SortedList, SortedSet
except ImportError:
    pass


sys.setrecursionlimit(12000 if sys.version_info >= (3, 12) else 3000)


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def linked_list(values):
    """[1, 2, 3] -> 1 -> 2 -> 3"""
    dummy = tail = ListNode()
    for v in values:
        tail.next = ListNode(v)
        tail = tail.next
    return dummy.next


def to_list(node):
    """1 -> 2 -> 3 -> [1, 2, 3]"""
    out = []
    while node:
        out.append(node.val)
        node = node.next
        if len(out) > 10000:
            raise ValueError("your linked list has a cycle")
    return out


def tree(values):
    """Build a tree from LeetCode's level-order list, e.g. [3, 9, 20, None, None, 15, 7]"""
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    queue, i = deque([root]), 1
    while queue and i < len(values):
        node = queue.popleft()
        for side in ("left", "right"):
            if i < len(values) and values[i] is not None:
                child = TreeNode(values[i])
                setattr(node, side, child)
                queue.append(child)
            i += 1
    return root


def tree_to_list(root):
    out, queue, count = [], deque([root]), 0
    while queue:
        node = queue.popleft()
        if node is None:
            out.append(None)
            continue
        count += 1
        if count > 10000:
            raise ValueError("your tree has a cycle")
        out.append(node.val)
        queue.append(node.left)
        queue.append(node.right)
    while out and out[-1] is None:
        out.pop()
    return out


def find_node(root, val):
    if root is None or root.val == val:
        return root
    return find_node(root.left, val) or find_node(root.right, val)


def run_operations(cls, operations, arguments):
    """For design problems: the first operation creates the object, the rest call its methods."""
    obj = cls(*copy.deepcopy(arguments[0]))
    results = [None]
    for name, args in zip(operations[1:], arguments[1:]):
        results.append(getattr(obj, name)(*copy.deepcopy(args)))
    return results


def _lists(x):
    return [_lists(i) for i in x] if isinstance(x, (list, tuple)) else x


def anyorder(x):
    """Sort a list so that answer order doesn't matter."""
    return sorted(_lists(list(x)), key=repr) if x is not None else None


def anyorder_nested(x):
    """Same, and the order inside each item doesn't matter either."""
    return sorted((sorted(_lists(i)) for i in x), key=repr) if x is not None else None


def _same(got, expected):
    if isinstance(expected, bool):
        return got is expected
    if isinstance(expected, float):
        return isinstance(got, (int, float)) and math.isclose(got, expected, rel_tol=1e-5, abs_tol=1e-5)
    if isinstance(expected, (list, tuple)):
        return (isinstance(got, (list, tuple, deque)) and len(got) == len(expected)
                and all(_same(g, e) for g, e in zip(got, expected)))
    return got == expected


def _short(x, limit=300):
    text = repr(x)
    return text if len(text) <= limit else text[:limit] + "..."


def _slow(number):
    print(f"....  test {number} has been running for 10 seconds. Your answer may be too slow or stuck")
    print("      in a loop. Press Ctrl+C in the terminal to stop it.", flush=True)


def _error_text(error, main_file):
    own = [f for f in traceback.extract_tb(error.__traceback__) if f.filename == main_file]
    return f"{type(error).__name__}: {error}" + (f" (line {own[-1].lineno})" if own else "")


def _matches(got, expected, args, check):
    try:
        return bool(check(got, expected, *args) if check else _same(got, expected))
    except Exception:
        return False  # the answer has the wrong type, e.g. None instead of a list


def _show(args, expected, got):
    print("      input:   ", ", ".join(_short(a) for a in args))
    print("      expected:", _short(expected))
    print("      got:     ", got)


def _ints(n, low, high, seed):
    """The same n made-up numbers every time, for large tests."""
    rand = random.Random(seed).random
    return [low + int(rand() * (high - low + 1)) for _ in range(n)]


def _shuffled(items, seed):
    rand, items = random.Random(seed).random, list(items)
    for i in range(len(items) - 1, 0, -1):
        j = int(rand() * (i + 1))
        items[i], items[j] = items[j], items[i]
    return items


def _more_tests(main_file):
    """Load _tests/<problem number>.py, which sits next to this file."""
    number = re.search(r"(\d{4})-", os.path.basename(main_file))
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_tests", f"{number[1]}.py") if number else ""
    if not os.path.exists(path):
        return [], []
    names = {"ints": _ints, "shuffled": _shuffled}
    with open(path, encoding="utf-8") as file:
        exec(compile(file.read(), path, "exec"), names)
    return names["CASES"], names["SPEED"]


def _with_limit(call, args, seconds):
    """Run the answer, but give up after a while. Returns (finished in time, result)."""
    if "debugpy" in sys.modules:  # no limit while debugging
        return True, call(*args)
    lock, state = threading.Lock(), {"running": True, "late": False}

    def stop():
        with lock:
            if state["running"]:
                state["late"] = True
                _thread.interrupt_main()

    timer = threading.Timer(seconds, stop)
    timer.daemon = True
    timer.start()
    try:
        got = call(*args)
        with lock:
            state["running"] = False
        return True, got
    except KeyboardInterrupt:
        if state["late"]:
            return False, None
        raise
    finally:
        state["running"] = False
        timer.cancel()


def _run_more(cases, speed, call, check, main_file):
    """Quiet unless something fails, and stops at the first failure. Returns (passed, note)."""
    for number, case in enumerate(cases, 1):
        *args, expected = case
        try:
            in_time, got = _with_limit(call, copy.deepcopy(args), 10)
            ok = in_time and _matches(got, expected, args, check)
            text = _short(got) if in_time else "nothing after 10 seconds (too slow, or stuck in a loop)"
        except Exception as error:
            ok, text = False, _error_text(error, main_file)
        if not ok:
            print(f"FAIL  extra test {number} of {len(cases)}")
            _show(args, expected, text)
            return number - 1, " (stopped at the first failure)"
    if cases:
        print(f"PASS  {len(cases)} extra tests")
    skipped = 0
    for number, (make_args, make_expected) in enumerate(speed, 1):
        args, expected, name = make_args(), make_expected(), f"speed test {number} of {len(speed)} (large input)"
        try:
            in_time, got = _with_limit(call, copy.deepcopy(args), 10)
            ok = in_time and _matches(got, expected, args, check)
            text = _short(got) if in_time else "nothing after 10 seconds, so a faster method is needed"
        except RecursionError:
            print(f"SKIP  {name}: too many nested calls to run it here")
            skipped += 1
            continue
        except Exception as error:
            ok, text = False, _error_text(error, main_file)
        if not ok:
            print(f"{'FAIL' if in_time else 'SLOW'}  {name}")
            _show(args, expected, text)
            return len(cases) + number - 1 - skipped, " (stopped at the first failure)"
        print(f"PASS  {name}")
    return len(cases) + len(speed) - skipped, f" ({skipped} skipped)" if skipped else ""


def run(tests, call, check=None):
    """Each test is (input, input, ..., expected)."""
    passed = 0
    main_file = call.__code__.co_filename
    try:
        for number, test in enumerate(tests, 1):
            *args, expected = test
            timer = threading.Timer(10, _slow, [number])
            timer.daemon = True
            timer.start()
            try:
                got = call(*copy.deepcopy(args))
                ok, text = _matches(got, expected, args, check), _short(got)
            except Exception as error:
                ok, text = False, _error_text(error, main_file)
            finally:
                timer.cancel()
            passed += ok
            print(f"{'PASS' if ok else 'FAIL'}  test {number}")
            if not ok:
                _show(args, expected, text)
        cases, speed = _more_tests(main_file)
        more = len(cases) + len(speed)
        if more and passed < len(tests):
            print(f"\n{passed}/{len(tests)} passed. {more} more tests will run once these pass.")
            return
        extra, note = _run_more(cases, speed, call, check, main_file) if more else (0, "")
        print(f"\n{passed + extra}/{len(tests) + more} passed{note}")
    except KeyboardInterrupt:
        print("\nStopped.")


__all__ = [n for n in list(globals()) if not n.startswith("_")]
