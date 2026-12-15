#!/usr/bin/env python3
"""Sample exact checks of arithmetic steps, not of an entire machine."""
from itertools import product
from math import comb, factorial


def check_codes():
    base = 3
    scale = base**4
    values = set()
    for length in range(1, 7):
        unit = scale**length
        for word in product([1, 2], repeat=length):
            code = int("".join(map(str, word)), base)
            for count in range(length + 1):
                for error in [1, 2, (unit - 1) // code, base**length]:
                    assert 0 < error * code < unit
                    value = error * (unit**3 + unit * code) - count
                    assert unit**3 <= value < unit**4
                    assert value not in values
                    values.add(value)
    print("PASS distinct codes", len(values))


def check_sign():
    count = 0
    for d in range(2, 51):
        for s in range(1, 201):
            b = d * (s + 1)
            assert comb(b + d - 1, d - 1) < d * comb(b - s - 1 + d - 1, d - 1)
            count += 1
    print("PASS strict inequalities", count)


def check_window():
    """Check the two convolution bounds and the cutoff factorization."""
    count = 0
    for d in range(2, 31):
        c = [comb(n + d - 1, d - 1) for n in range(256)]
        for s in range(2, 129):
            u = s - 2
            f = sum(c[i] * c[u-i] for i in range(u+1))
            assert f == comb(u + 2*d - 1, 2*d - 1)
            assert c[2*s-2] <= c[s-1]**2
            left = f * factorial(2*d-1)
            right = c[s-1]**2 * factorial(d-1)**2 * (s-1)
            for i in range(d-1):
                left *= s+i
                right *= s+d-1+i
            assert left == right
            assert f * factorial(2*d-1) >= c[u] * (u+1)**d * factorial(d-1)
            count += 1
    print("PASS first width bounds", count)


def check_extension_series():
    """Compare the free-product recurrence with the two-variable inverse."""
    from collections import Counter
    from itertools import chain

    limit = 24
    for lengths in ([], [1], [2, 2, 5, 8], [2, 4, 8, 16]):
        # Number of diagonal paths using the given inverse Hilbert series.
        alphabet = 18
        terms = [(1, alphabet), (2, -alphabet), (3, 1)]
        terms.extend((3+r, 1) for r in lengths)
        paths = [1]
        for n in range(1, limit + 1):
            paths.append(sum(k*paths[n-a] for a, k in terms if n >= a))
        words = Counter({(n, n): h for n, h in enumerate(paths)})
        for n in range(limit+1):
            for i in range(n+1):
                for r in lengths:
                    for j in range(n-r-2):
                        words[i, n] += words[i-r-2-j, n-r-3-j] * paths[j]
        inverse_terms = list(chain(((a, a, k) for a, k in terms),
                                   ((r+2, r+3, 1) for r in lengths)))
        for n in range(limit+1):
            for i in range(n+1):
                assert words[i, n] == int(n == 0) + sum(
                    k*words[i-a, n-b] for a, b, k in inverse_terms)
    print("PASS extension series through width", limit)


if __name__ == "__main__":
    check_codes()
    check_sign()
    check_window()
    check_extension_series()
