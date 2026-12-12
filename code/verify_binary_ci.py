"""Exact finite checks for the binary quadratic complete intersections (Python >=3.8)."""

from itertools import combinations, product
from math import comb, factorial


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


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Please run without -O so that assertions are enabled.")
    for n in range(2, 8):
        check(n)
    print("d  sum  contributions in increasing s (formula only)")
    for d in range(7, 17):
        terms = [contribution(s, d - 4 * s) for s in range(1, (d - 3) // 4 + 1)]
        print(d, sum(terms), *terms, sep="  ")
