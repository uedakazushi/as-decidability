"""Finite checks for ft-minimal, ft-all, ft-shift and ft-component.

The modular rank concerns one edge, not the full indexed deformation complex.
"""
from itertools import combinations, combinations_with_replacement, product
from math import isqrt


def add(x, y, m, sign=1):
    return tuple((a + sign*b) % m for a, b in zip(x, y))


def check_group(m):
    H = list(product(range(m), repeat=2))

    def apply(g, j):
        a, b = g
        return ((j+a) % m, b*j % m)

    def alpha(g, l):
        return g[0]*l[1] % m

    for g, h in product(H, repeat=2):
        for j in range(m):
            k, b = apply(g, j)
            t, e = apply(h, k)
            s, f = apply(add(g, h, m), j)
            assert t == s and (b+e-f) % m == alpha(g, h)
        # Inverse cocycle, conjugation by P^-_(h_2,-h_1).
        l = (h[1], -h[0])
        assert (alpha(l, g)-alpha(g, l)) % m == sum(x*y for x, y in zip(g, h)) % m
    pairs = list(combinations(H, 2))
    for h in H[1:]:
        assert all({add(x, h, m) for x in pair} != set(pair) for pair in pairs)
        unused = set(H)
        I = set()
        while unused:
            x = unused.pop()
            I.add(x)
            unused.difference_update((add(x, h, m), add(x, h, m, -1)))
        assert len(I) >= 3 and all(add(x, h, m) not in I for x in I)
    print("group", m, "pairs", len(pairs))


def check_nonresonance(m):
    H = list(product(range(m), repeat=2))
    d = len(H)
    plus = [[H.index(add(x, y, m)) for y in H] for x in H]
    minus = [[H.index(add(x, y, m, -1)) for y in H] for x in H]
    total = 0
    for r in (1, 2):
        for N in combinations(range(d), r):
            rest = [i for i in range(d) if i not in N]
            x = rest[0]
            for P in combinations_with_replacement(rest, r):
                w = [0] * d
                for i in N:
                    w[i] -= 1
                for i in P:
                    w[i] += 1
                assert any(w[plus[i][a]] - w[minus[i][a]] !=
                           w[plus[x][a]] - w[minus[x][a]]
                           for i in rest[1:] for a in range(1, d))
                total += 1
    print("nonresonance", m, total)


def check_squares():
    for d in range(160000, 1000000):
        r = 8 + d % 8
        a = isqrt(d // r)
        a -= 1 - a % 2
        q, rem = divmod(d - r*a*a, 8)
        assert rem == 0 and 0 <= q and q*q < r*d
        assert (a-3)**2 >= 4*q
    print("odd squares", 840000)


def check_edge():
    # D_2 on the translation basis, Fourier sum with the two free indices.
    p, m = 1009, 3
    H = list(product(range(m), repeat=2))
    zeta = next(z for z in range(2, p) if pow(z, m, p) == 1)
    zero = H[0]
    opposite = {a: add(zero, a, m, -1) for a in H}
    reps = [a for a in H if a < opposite[a]]
    q = dict(zip(reps, (2, 3, 5, 7)))
    q.update({opposite[a]: pow(q[a], -1, p) for a in reps})
    q[zero] = 1
    pairs = list(combinations(H, 2))

    def twist(i, j, sign):
        for a, b in product(range(m), repeat=2):
            exponent = -sign * (i[0]-a)*(j[1]-b)
            yield (a, i[1]), (j[0], b), pow(zeta, exponent, p)*pow(m, -1, p) % p

    def reduce_word(i, j):
        for k, l, c in twist(i, j, 1):
            if k <= l:
                yield (k, l), c
            else:
                yield (l, k), c*q[add(l, k, m, -1)] % p

    reductions = {(i, j): list(reduce_word(i, j)) for i, j in product(H, repeat=2)}
    # Columns of the two infinitesimal basis changes, then four parameters.
    cols = {(side, i, j): {} for side, i, j in product(range(2), H, H)}
    variations = {a: {} for a in reps}

    def accumulate(vec, row, value):
        res = (vec.get(row, 0)+value) % p
        if res:
            vec[row] = res
        else:
            vec.pop(row, None)

    for i, j in pairs:
        h = add(j, i, m, -1)
        test = {}
        for x, y, mult in ((i, j, 1), (j, i, -q[h])):
            for k, l, coeff in twist(x, y, -1):
                value = mult * coeff
                for out, r in reductions[k, l]:
                    row = (i, j, out)
                    accumulate(test, row, r*value)
                    if x == j:
                        direction = 1 if h in reps else -1
                        accumulate(variations[min(h, opposite[h])], row, direction*r*value)
                for t in H:
                    for out, r in reductions[t, l]:
                        accumulate(cols[0, k, t], (i, j, out), r*value)
                    for out, r in reductions[k, t]:
                        accumulate(cols[1, l, t], (i, j, out), r*value)
        assert not test

    pivots = {}
    for batch, expected in ((cols, 160), (variations, 164)):
        for vec in batch.values():
            while vec:
                pivot = min(vec)
                factor = vec[pivot]
                if pivot not in pivots:
                    inv = pow(factor, -1, p)
                    pivots[pivot] = {k: x*inv % p for k, x in vec.items()}
                    break
                for r, x in pivots[pivot].items():
                    accumulate(vec, r, -factor*x)
        assert len(pivots) == expected
        print("rank over F_1009", len(pivots))


if __name__ == "__main__":
    for m in (3, 5, 7, 9):
        check_group(m)
    for m in (3, 5):
        check_nonresonance(m)
    check_edge()
    check_squares()
