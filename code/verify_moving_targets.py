"""Finite checks of mv-index, mv-sizes, mv-order. Standard library only.

A skew matrix records exponents for a primitive h-th root, including h=1.
All projective actions below use row vectors and exact exponents.
"""
from itertools import combinations, product
from math import gcd, isqrt
from random import Random


def triangle(q, j, a, b, h):
    return (q[j][a] + q[a][b] - q[j][b]) % h


def root_index(q, subset, j, h):
    # Count images of the character map directly, including composite orders.
    rest = [a for a in subset if a != j]
    rows = [tuple(triangle(q, j, a, b, h) for b in rest) for a in rest]
    image = {tuple(0 for _ in rest)}
    for row in rows:
        image = {
            tuple((v + u * y) % h for v, y in zip(x, row))
            for x in image for u in range(h)
        }
    r = isqrt(len(image))
    assert r * r == len(image)
    return r


def skew(d, values):
    q = [[0] * d for _ in range(d)]
    for (a, b), value in zip(combinations(range(d), 2), values, strict=True):
        q[a][b], q[b][a] = value, -value
    return q


def verify_three(q, subset, h):
    j, a, b = subset
    c = triangle(q, j, a, b, h)
    r = h // gcd(h, c)
    assert {root_index(q, subset, v, h) for v in subset} == {r}

    def apply(i, k, u):
        # X_j=1. X_a is diagonal, X_b sends e_u to e_{u+1}.
        return (u + (k == b)) % r, (i * q[j][k] - (k == a) * u * c) % h

    for i in (-2, 0, 3):
        for x in subset:
            assert len({apply(i, x, u)[0] for u in range(r)}) == r
        for x, y in combinations(subset, 2):
            for u in range(r):
                v, e = apply(i, x, u)
                w, f = apply(i + 1, y, v)
                z, g = apply(i, y, u)
                t, k = apply(i + 1, x, z)
                assert w == t and (e + f - g - k - q[x][y]) % h == 0
    return r


def check():
    uniform = triples = for_bases = 0
    rng = Random(108)
    for h in range(1, 9):
        for t in range(1, 8):
            if h ** (t - 1) > 20000:
                continue
            size = t * (t - 1) // 2
            q = skew(t, [1] * size)
            assert root_index(q, range(t), 0, h) == h ** ((t - 1) // 2)
            uniform += 1
            z = skew(t, [rng.randrange(h) for _ in range(size)])
            assert len({root_index(z, range(t), j, h) for j in range(t)}) == 1
            for_bases += t
    for h in range(1, 5):
        for values in product(range(h), repeat=6):
            q = skew(4, values)
            for subset in combinations(range(4), 3):
                verify_three(q, subset, h)
                triples += 1
    q = skew(4, [0, 0, 0, 3, 2, 2])
    assert [verify_three(q, s, 6) for s in combinations(range(4), 3)] == [2, 3, 3, 2]
    print(f"OK: {uniform} uniform indices, {for_bases} reference choices,"
          f" {triples} triple comparisons, orders [2, 3, 3, 2]")


if __name__ == "__main__":
    check()
