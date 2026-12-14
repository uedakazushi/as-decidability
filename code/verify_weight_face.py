#!/usr/bin/env python3
"""Check the weight-zero bar comparison in wfd-edge over F_1009.

Tensor the two-way feedback example (u,v,b,c)=(5,3,4,4) with two
commuting square-zero generators of weights -3 and 2. The middle factor
has two letters and no assumed quadratic presentation. Compute actual
module bar ranks, including weights outside the boundary. This is a
finite check of the comparison, not an all-degree Koszul test.
"""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import product
from verify_weight_feedback import normal, irreducible, u, v, b, c

PRIME = 1009
WEIGHTS = (-3, -1, 0, 0, 1, 2)
CUTS = sorted(set(WEIGHTS))
TOP = 5
PARAMS = {u: 5, v: 3, b: 4, c: 4}
BASIS = [
    left + tuple(x + 1 for x in w) + right
    for left, right in product([(), (0,)], [(), (5,)])
    for i in range(5) for w in product(range(4), repeat=i) if irreducible(w)
]
assert len(BASIS) == len(set(BASIS)) == 64


@lru_cache(None)
def multiply(x, y):
    word = x + y
    if word.count(0) > 1 or word.count(5) > 1:
        return ()
    left = (0,) if 0 in word else ()
    right = (5,) if 5 in word else ()
    middle = tuple(i-1 for i in word if i not in (0, 5))
    return tuple((left + tuple(i+1 for i in term) + right, coeff)
                 for term, value in normal(middle).items()
                 if (coeff := int(value.subs(PARAMS)) % PRIME))


def check_products():
    def compose(terms, last, right):
        result = Counter()
        for word, v in terms:
            args = (word, last) if right else (last, word)
            for z, w in multiply(*args):
                result[z] += v*w
        return {z: a % PRIME for z, a in result.items() if a % PRIME}

    for x, y in product(BASIS, repeat=2):
        if len(x)+len(y) > TOP:
            continue
        for z, coeff in multiply(x, y):
            assert z in BASIS and len(z) == len(x)+len(y)
            assert sum(WEIGHTS[i] for i in z) == sum(WEIGHTS[i] for i in x+y)
            if x:
                assert z[0] <= x[0] or WEIGHTS[z[0]] == WEIGHTS[x[0]]
        for z in BASIS:
            if len(x)+len(y)+len(z) <= TOP:
                assert compose(multiply(x, y), z, True) == compose(multiply(y, z), x, False)


def rank(columns):
    pivots = {}
    for column in columns:
        while column:
            r = max(column)
            if r not in pivots:
                t = pow(column[r], -1, PRIME)
                pivots[r] = {i: x*t % PRIME for i, x in column.items()}
                break
            t = column[r]
            for i, x in pivots[r].items():
                z = (column.get(i, 0) - t*x) % PRIME
                if z:
                    column[i] = z
                else:
                    column.pop(i, None)
    return len(pivots)


def homology(cut, pure):
    def upper(x):
        return all(WEIGHTS[i] > cut for i in x)

    def same(x):
        return all(WEIGHTS[i] == cut for i in x)

    allowed = same if pure else lambda x: True
    blocks = [x for x in BASIS if x and allowed(x)]
    starts = [()] if pure else [x for x in BASIS if upper(x)]
    spaces = defaultdict(list)

    def extend(row, n, w):
        spaces[n, w, len(row)-1].append(row)
        if n < TOP:
            for x in blocks:
                if n + len(x) <= TOP:
                    extend(row + (x,), n+len(x), w+sum(WEIGHTS[i]-cut for i in x))

    for x in starts:
        extend((x,), len(x), sum(WEIGHTS[i]-cut for i in x))

    def boundary(row, positions):
        result = {}
        for r in range(len(row)-1):
            if r == 0 and pure:
                continue
            for z, a in multiply(row[r], row[r+1]):
                if not allowed(z) or (not r and not upper(z)):
                    continue
                i = positions[row[:r]+(z,)+row[r+2:]]
                result[i] = (result.get(i, 0) + (-1)**r * a) % PRIME
        return {i: x for i, x in result.items() if x}

    dims = Counter({key: len(rows) for key, rows in spaces.items()})
    for (n, w, i), rows in spaces.items():
        if not i:
            continue
        target = n, w, i-1
        index = {x: k for k, x in enumerate(spaces.get(target, ()))}
        r = rank(boundary(row, index) for row in rows)
        dims[n, w, i] -= r
        dims[target] -= r
    assert min(dims.values()) >= 0
    return +dims, sum(map(len, spaces.values()))


if __name__ == "__main__":
    check_products()
    for cut in CUTS:
        full, size = homology(cut, False)
        factor, _ = homology(cut, True)
        assert all(w <= 0 for n, w, i in full)
        assert {k: x for k, x in full.items() if k[1] == 0} == factor
        print(cut, size, [sum(x for (n, w, i), x in factor.items() if n == a)
                          for a in range(TOP+1)])
    print("PASS")
