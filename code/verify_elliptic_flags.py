"""Exact checks of the continued fractions, cubic limit and Hilbert identities.

The theta identity and the theorems in sections/fo-*.tex have separate proofs.
This program checks the integer and permutation calculations in those proofs.
"""
from collections import Counter
from itertools import permutations
from math import comb, gcd


def negative_fraction(n, k):
    diagonal = []
    while k:
        q = (n + k - 1) // k
        diagonal.append(q)
        n, k = k, q * k - n
    return diagonal


def det(diag):
    a, b = 1, 0
    for x in diag:
        a, b = x * a - b, a
    return a


def columns(diag):
    k = [det(diag[i + 1:]) for i in range(len(diag))]
    ell = [det(diag[:i]) for i in range(len(diag))]
    return k, ell


def mult(diag, v):
    assert len(diag) == len(v)
    return [x * v[i] - (v[i - 1] if i else 0)
            - (v[i + 1] if i + 1 < len(v) else 0)
            for i, x in enumerate(diag)]


def check_pair(n, k):
    diag = negative_fraction(n, k)
    g = len(diag)
    assert det(diag) == n and min(diag) >= 2
    K, L = columns(diag)
    assert K[0] == k and L[0] == 1
    assert mult(diag, K) == [n] + [0] * (g - 1)
    assert mult(diag, L) == [0] * (g - 1) + [n]
    minus = [diag[0] - 1] + diag[1:]
    assert det(minus) == n - k and columns(minus)[0] == K
    assert mult(minus, K) == [n - k] + [0] * (g - 1)
    assert mult(minus, L) == [n * (i == g - 1) - (i == 0) for i in range(g)]
    while len(minus) > 1 and minus[0] == 1:
        u, v = columns(minus)
        assert u[0] - u[1] == n - k and v[0] == v[1]
        minus = [minus[1] - 1] + minus[2:]
        assert columns(minus) == (u[1:], v[1:])
    assert minus == (negative_fraction(n - k, k % (n - k)) if n - k > 1 else [1])
    if k > 1:
        plus = diag[1:]
        assert plus == negative_fraction(k, (-n) % k)
        assert mult(plus, K[1:]) == [k] + [0] * (g - 2)
        assert mult(plus, L[1:]) == [n * (i == g - 2) + (i == 0) for i in range(g - 1)]
    assert comb(n - k, 2) + comb(k, 2) + k * (n - k) == comb(n, 2)


def cubic():
    result = Counter({(0, 1, 2): 1})
    for i, c in [(0, 1), (1, 2), (0, 1)]:
        for p, a in list(result.items()):
            q = list(p)
            q[i], q[i + 1] = q[i + 1], q[i]
            result[tuple(q)] -= a * c
    for p in permutations(range(3)):
        inversions = sum(x > y for i, x in enumerate(p) for y in p[i + 1:])
        assert result[p] == 2 * (-1) ** inversions


def quotient(k):
    n = 2 * k + 1
    for i in range(1, n + 1):
        b = comb(n, i) - n * comb(k, i - 1)
        assert b >= 0 and (b == 0) == (i <= 2)
        if i == 3:
            assert 6 * b == k * (k + 1) * n
    for j in range(n + 1):
        assert sum((-1)**i * comb(j, i) * comb(n - i + k - 1, k)
                   for i in range(j + 1)) == (comb(n + k - j - 1, k - j) if j <= k else 0)


if __name__ == "__main__":
    cubic()
    count = 0
    for n in range(2, 151):
        for k in range(1, n):
            if gcd(n, k) == 1:
                check_pair(n, k)
                count += 1
    for k in range(2, 42):
        quotient(k)
    print(f"PASS cubic, {count} coprime pairs through 150, quotient k=2..41")
