"""Verify lv-compute over Q for E = Q[x,y]/(x^3,y^3), through width 6.

Compute the map to the right candidate complex on chains. The quotient
retains the first block and sends the other blocks to the exterior algebra.
All ranks use exact elimination, including the projected cycle space.
"""

from fractions import Fraction
from itertools import product

LETTERS = ((1, 0), (0, 1))
BLOCKS = tuple(b for b in product(range(3), repeat=2) if sum(b))
EXTERIOR = tuple(product(range(2), repeat=2))


def words(n):
    if not n:
        yield ()
    for a in BLOCKS:
        if sum(a) <= n:
            for tail in words(n - sum(a)):
                yield (a,) + tail


def split(word):
    """Cobar differential in the signs of rc-base."""
    shift = 0
    for i, a in enumerate(word):
        for b in BLOCKS:
            c = (a[0] - b[0], a[1] - b[1])
            if c in BLOCKS:
                yield word[:i] + (b, c) + word[i + 1:], (-1)**(shift + sum(b))
        shift += sum(a) - 1


def project(word):
    first, *tail = word
    if any(b not in LETTERS for b in tail) or len(set(tail)) < len(tail):
        return {}
    index = first, tuple(int(b in tail) for b in LETTERS)
    return {index: -1 if tuple(tail) == LETTERS[::-1] else 1}


def differential(pair):
    first, tail = pair
    column = {}
    for i, b in enumerate(LETTERS):
        if tail[i] or not first[i]:
            continue
        a = (first[0] - b[0], first[1] - b[1])
        t = (tail[0] + b[0], tail[1] + b[1])
        column[a, t] = (-1)**(sum(a) + i * tail[0])
    return column


def rank(columns):
    rows = {}
    for column in columns:
        u = dict(column)
        while u:
            pivot = max(u)
            if pivot not in rows:
                rows[pivot] = {b: Fraction(v, u[pivot]) for b, v in u.items()}
                break
            a = u[pivot]
            for b, c in rows[pivot].items():
                u[b] = u.get(b, 0) - a * c
                if not u[b]:
                    del u[b]
    return len(rows)


def tag(i, column):
    return {(i, key): value for key, value in column.items()}


def check():
    found = {}
    for n in range(2, 7):
        basis = list(words(n))
        k_basis = [(a, b) for a in BLOCKS for b in EXTERIOR if sum(a) + sum(b) == n]
        for j in range(1, 4):
            p = [w for w in basis if n - len(w) == j]
            k = [w for w in k_basis if sum(w[0]) == j + 1]
            incoming = [differential(w) for w in k_basis if sum(w[0]) == j + 2]
            v = len(k) - rank(incoming) - rank(differential(w) for w in k)
            dp = [dict(split(w)) for w in p]
            projection = [project(w) for w in p]
            for w, column, image in zip(p, dp, projection):
                left = {}
                for key, value in column.items():
                    for pair, sign in project(key).items():
                        left[pair] = left.get(pair, 0) + sign * value
                assert {b: x for b, x in left.items() if x} == (
                    {b: sign * x for pair, sign in image.items()
                     for b, x in differential(pair).items()}
                ), w
            # Rank of pi(ker d_P) modulo im d_K from a single block matrix.
            joint = [tag(0, a) | tag(1, b) for a, b in zip(dp, projection)]
            joint.extend(tag(1, b) for b in incoming)
            lifted = rank(joint) - rank(dp) - rank(incoming)
            assert 0 <= lifted <= v
            if v:
                found[n, j] = v, lifted, v - lifted
    assert found == {(3, 1): (2, 2, 0), (6, 3): (1, 0, 1)}
    print("PASS (width,j) -> (V,L,U):", found)


if __name__ == "__main__":
    check()
