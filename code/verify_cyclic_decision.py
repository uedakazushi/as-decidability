#!/usr/bin/env python3
"""Exact QQ checks of the 18-letter cyclic lift, through width four.

Build cyclic derivatives directly and eliminate ALL insertions in the
free algebra. No recurrence or normal-form rule is used for the ranks.
"""
from collections import Counter
from math import gcd

OLD = ("a", "b", "x", "s0", "s1")
NEW = tuple(f"z{i}" for i in range(4)) + ("c", "p1", "p2", "p3")
LETTERS = OLD + NEW + tuple("u" + x for x in OLD)
SIZE = len(LETTERS)


def relations(t):
    # Rows (1, X) acted on by translation X -> X+1.
    old = [
        [(1, "a", "s1"), (-t, "a", "s0")],
        [(1, "s0", "x"), (-1, "x", "s0")],
        [(1, "s1", "x"), (-1, "x", "s1"), (-1, "x", "s0")],
        [(1, "s1", "b")],
    ]
    terms = [(k, (f"z{i}", l, r)) for i, row in enumerate(old) for k, l, r in row]
    terms.extend((1, ("c", l, r)) for l, r in
                 [("p1", "p3"), ("p3", "p1"), ("p2", "p2")])
    for x in OLD:
        terms.extend([(1, ("u"+x, "u"+x, "p1")), (1, (x, "u"+x, "p2"))])
    rows = [Counter() for _ in LETTERS]
    for k, word in terms:
        for i in range(3):
            x, y, z = map(LETTERS.index, word[i:] + word[:i])
            rows[x][SIZE*y + z] += k
    return [{i: a for i, a in row.items() if a} for row in rows]


def quotient_dimension(rows, n):
    # Fraction-free elimination at the largest word in the current row.
    pivots = {}
    for i in range(n-1):
        suffixes = SIZE**(n-i-2)
        for prefix in range(SIZE**i):
            for tail in range(suffixes):
                shift = prefix * SIZE**2 * suffixes + tail
                for row in rows:
                    v = {shift+k*suffixes: b for k, b in row.items()}
                    while v:
                        k = max(v)
                        if k not in pivots:
                            pivots[k] = v
                            break
                        p = pivots[k]
                        u, w = v[k], p[k]
                        g = gcd(u, w)
                        u, w = u//g, w//g
                        if w != 1:
                            v = {j: w*h for j, h in v.items()}
                        for j, b in p.items():
                            c = v.get(j, 0) - u*b
                            if c:
                                v[j] = c
                            else:
                                v.pop(j, None)
    return SIZE**n - len(pivots)


def main():
    assert SIZE == 18
    expected = [1, SIZE, SIZE**2-SIZE, SIZE**3-2*SIZE**2+1]
    expected.append(SIZE*(expected[3]-expected[2])+expected[1])
    for t in [1, 2, -1]:
        rows = relations(t)
        dims = [1, SIZE] + [quotient_dimension(rows, n) for n in (2, 3, 4)]
        assert dims[:4] == expected[:4]
        assert dims[4] == expected[4] + int(t == 1)
        print("PASS QQ", "parameter", t, "dimensions", dims)


if __name__ == "__main__":
    main()
