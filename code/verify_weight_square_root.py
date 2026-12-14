"""Exact overlap and dual checks for the square-root obstruction family.

The coefficient of y1*y2 is an indeterminate.  A term records its exponent
as a separate integer.  The two-vertex model switches vertex only at the
extra letter.  This is a finite check of the examples, not a test of the
global Koszul locus.
"""
from collections import defaultdict
from functools import lru_cache
from itertools import combinations, combinations_with_replacement
from math import comb

import sympy as sp


def permutation(i):
    return 3 - i if i in (1, 2) else i


def verify(m):
    # 0 = x, m+1 = z in E.  In the two-vertex dual use 1,...,m,m+1
    # for the y's and epsilon.  Numbers in the third slot are powers of c.
    z = m + 1

    def rule(a, b, state):
        assert a >= b
        if state is not None and a == b == z:
            return [((1, 2), 1, 1)]
        if a == b:
            return []
        if a == z and b == 0:
            return [((0, z), -1, 0), ((1, 2), 1, 1)]
        if a == z:
            return [((b if state == 1 else permutation(b), z), -1, 0)]
        return [((b, a), -1 if b == 0 else 1, 0)]

    @lru_cache(None)
    def reduce_word(word, state, right_first):
        order = range(len(word) - 1)
        for j in (reversed(order) if right_first else order):
            if word[j] < word[j + 1]:
                continue
            at = state
            if at is not None:
                at ^= word[:j].count(z) % 2
            total = defaultdict(int)
            for pair, scalar, power in rule(*word[j:j+2], at):
                changed = word[:j] + pair + word[j+2:]
                assert changed < word
                for (basis, exponent), coeff in reduce_word(
                        changed, state, right_first).items():
                    total[basis, power + exponent] += scalar * coeff
            return {k: v for k, v in total.items() if v}
        return {(word, 0): 1}

    overlaps = []
    for state in (None, 0, 1):
        letters = range(int(state is not None), z + 1)
        count = 0
        for triple in combinations_with_replacement(letters, 3):
            word = triple[::-1]
            assert reduce_word(word, state, False) == reduce_word(word, state, True)
            count += 1
        assert count == comb(len(letters) + 2, 3)
        overlaps.append(count)

        # The coefficient of the top word at c=1 gives a perfect pairing.
        top = tuple(letters)
        for i in range(len(top) + 1):
            left = list(combinations(top, i))
            right = list(combinations(top, len(top) - i))
            matrix = sp.zeros(len(left), len(right))
            for a, v in enumerate(left):
                for b, w in enumerate(right):
                    out = reduce_word(v + w, state, False)
                    matrix[a, b] = sum(k for (u, _), k in out.items() if u == top)
            assert matrix.det() != 0

    # Independent pairing check of the dual, including the sign of c*ZX.
    def vec(entries):
        v = sp.zeros(1, (m+2)**2)
        for (a, b), coeff in entries.items():
            v[(m+2)*a+b] += coeff
        return v

    c = sp.Symbol("c")
    rel = []
    for b, a in combinations_with_replacement(range(z+1), 2):
        terms = {(a, b): 1}
        for word, coeff, power in rule(a, b, None):
            terms[word] = -coeff * c**power
        rel.append(vec(terms))
    dual = [vec({(0, z): 1, (z, 0): -1})]
    for i in range(1, z):
        dual.append(vec({(0, i): 1, (i, 0): -1}))
        dual.append(vec({(z, i): 1, (permutation(i), z): -1}))
    for i, j in combinations(range(1, z), 2):
        dual.append(vec({(i, j): 1, (j, i): 1,
                         (z, 0): c if (i, j) == (1, 2) else 0}))
    r = sp.Matrix.vstack(*rel)
    u = sp.Matrix.vstack(*dual)
    assert r.rank() + u.rank() == (m+2)**2 and (r * u.T).is_zero_matrix
    return overlaps


if __name__ == "__main__":
    for size in range(3, 7):
        print("m =", size, "overlaps [E, state 0, state 1] =", verify(size), "PASS")
