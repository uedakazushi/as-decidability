"""Exact finite checks for the binary quadratic complete intersections (Python >=3.8)."""

from itertools import combinations, combinations_with_replacement, product
from collections import Counter
from math import comb, factorial, prod


def check(n):
    M = 1 << n
    spectra = set()
    for tail in product(*(range(i - 1) for i in range(2, n + 1))):
        p = (0, 0) + tail  # p[0] unused
        a = [0, M // 2]
        for i in range(2, n + 1):
            b = a[i - 1] + a[p[i]]
            assert b % 2 == 0, p
            a.append(b // 2)
        unit = pow(a[n], -1, M)
        a = [(unit * x) % M for x in a]
        assert (a[0], a[1], a[n]) == (0, M // 2, 1), p
        for i in range(1, n + 1):
            assert (a[i] & -a[i]) == 1 << (n - i), p
            assert (2 * a[i] - a[i - 1] - a[p[i]]) % M == 0, p
        spectra.add(frozenset(a))
        weights = {1} | {(2*x) % M for x in a[1:]}
        assert len(weights) == n + 1 and 0 in weights
        # A single label is identified by the scaled internal multiplier and
        # the external products when some exponent is odd (Theorem ba-all).
        for j, e in ((1, 0), (0, 1), (M//2, 1)):
            labels = {((theta+3*j*h) % (3*M), (e*h) % M)
                      for h in weights for theta in (M//2, -M//2, 3*M//2)}
            assert len(labels) == 3*(n+1)

        sums = {0}
        for x in a[1:]:
            sums |= {(t + x) % M for t in sums}
        assert sums == set(range(M)), p

        # Basis y_0^2 and y_i y_j (i < j), except y_0 y_n.
        pairs = {(a[i] + a[j]) % M for i, j in combinations(range(n + 1), 2)
                 if (i, j) != (0, n)}
        assert len(pairs) + 1 == comb(n + 1, 2) and 0 not in pairs, p
        assert a[n] not in pairs, p
        for i in range(1, n + 1):
            for k in (range(n - 1) if i < n else range(1, n)):
                assert (2 * a[i] + a[k] - a[n]) % M not in a, (p, i, k)

        # All weights with repetitions, after deleting one y_0 and one y_n.
        T = (sum(a) + a[n]) % M
        rest = {0}
        for _ in range(n - 1):
            rest = {(t + x) % M for t in rest for x in a}
        assert set(range(M)) - rest == {(T - a[n]) % M}, p
    assert len(spectra) == factorial(n - 1)
    print(f"n={n}  M={M}  choices={len(spectra)}  PASS")


def contribution(s, m):
    M = 1 << (m - 1)
    return factorial(m - 2) * (comb(s + M**2 - 1, s)
           - (1 + (m % 2 == 0)) * comb(s + M**2 // 4 - 1, s))


def irreducibles(s, m):
    M = 1 << (m - 1)
    return factorial(m - 2) * (comb(s + M**2 + 3*m*M - 1, s)
           - (1 + (m % 2 == 0)) * comb(s + M**2//4 + 3*m*M//2 - 1, s))


def graph_counts(s, m):
    M = 1 << (m - 1)
    total, components = 0, 0
    labels = list(product(range(M), repeat=2))
    for word in combinations_with_replacement(labels, s):
        parity = {i % 2 for pair in word for i in pair}
        if 1 not in parity or (m % 2 == 0 and 0 not in parity):
            continue
        total += 1
        eligible = Counter(pair for pair in word if sum(pair) % M == 0)
        components += prod(comb(k + 3*m, k) for k in eligible.values())
    assert total * factorial(m-2) == contribution(s, m)
    assert components * factorial(m-2) == irreducibles(s, m)
    print(f"s={s} m={m} per spectrum: connected={total} irreducible={components}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Please run without -O so that assertions are enabled.")
    for n in range(2, 8):
        check(n)
    for m in (3, 4):
        for s in range(1, 4):
            graph_counts(s, m)
    print("d  connected  irreducible  connected in increasing s (formula only)")
    for d in range(7, 17):
        terms = [contribution(s, d - 4 * s) for s in range(1, (d - 3) // 4 + 1)]
        irr = sum(irreducibles(s, d-4*s) for s in range(1, len(terms)+1))
        print(d, sum(terms), irr, *terms, sep="  ")
