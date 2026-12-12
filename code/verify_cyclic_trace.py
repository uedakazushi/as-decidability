#!/usr/bin/env python3
"""Exact small-d check of cyclic trace interpolation, without Fourier modes.

H=(I-tS)^(-d), S[p,p+1]=1 cyclically. The basis of D is
t^r (E[p,p+r]-E[d-1,d-1+r]) for 2 <= r < d and 0 <= p < d-1.
The form uses the unnormalized trace tr(H D H D). All arithmetic is integral.
"""
from math import comb, factorial, prod


def check(condition, message):
    if not condition:
        raise ArithmeticError(message)


def check_negative_definite(matrix):
    """Bareiss pivots on the negative are its successive leading minors."""
    a = [[-x for x in row] for row in matrix]
    previous = 1
    for k in range(len(a)):
        pivot = a[k][k]
        check(pivot > 0, f"nonpositive minor of order {k + 1}")
        for i in range(k + 1, len(a)):
            for j in range(k + 1, len(a)):
                value = pivot * a[i][j] - a[i][k] * a[k][j]
                a[i][j], rem = divmod(value, previous)
                check(rem == 0, "inexact Bareiss division")
        previous = pivot
    return previous


def verify(d):
    nodes = [j * d for j in range(1, d + 1)]
    extra = (d + 1) * d
    h = [comb(k + d - 1, d - 1) for k in range(extra + 1)]
    scale = d ** (d - 1) * factorial(d - 1)

    def weights(n):
        # Lagrange interpolation on d,2d,...,d^2 with common denominator scale.
        return [(-1) ** (d - 1 - j) * comb(d - 1, j)
                * prod(n - y for y in nodes if y != x)
                for j, x in enumerate(nodes)]

    at_one, at_extra = weights(1), weights(extra)

    def extrapolate(coefficient):
        values = [coefficient(n) for n in nodes]
        check(sum(w * c for w, c in zip(at_extra, values))
              == scale * coefficient(extra), "extra coefficient mismatch")
        return sum(w * c for w, c in zip(at_one, values))

    # Linear term tr(H t^r S^r).
    for r in range(1, d + 1):
        check(extrapolate(lambda n: d * h[n - r]) == (d * scale if r == 1 else 0),
              f"linear interpolation mismatch at width {r}")

    def entry(left, right):
        p, r = left
        q, s = right

        def coefficient(n):
            # tr(H E[i,i+r] H E[j,j+s]) = H[j+s,i] H[i+r,j].
            total = n - r - s
            return sum(sign_i * sign_j * h[k] * h[total - k]
                       for i, sign_i in ((p, 1), (d - 1, -1))
                       for j, sign_j in ((q, 1), (d - 1, -1))
                       for k in range((i - j - s) % d, total + 1, d))

        return extrapolate(coefficient)

    basis = [(p, r) for r in range(2, d) for p in range(d - 1)]
    matrix = [[entry(x, y) for y in basis] for x in basis]
    check(matrix == [list(row) for row in zip(*matrix)], "asymmetric form")
    det = check_negative_definite(matrix)
    print(f"d={d}  dim={len(basis)}  extra={extra}  negative definite  "
          f"digits(det(-{scale} Q))={len(str(det))}")


def verify_intervals(d):
    """Check all determinant terms, including both widths in a diagonal entry."""
    from itertools import permutations, product

    count = swaps = 0
    for cols in permutations(range(d)):
        choices = [(0, d) if q == p else ((q - p) % d,) for p, q in enumerate(cols)]
        for widths in product(*choices):
            k, remainder = divmod(sum(widths), d)
            check(remainder == 0, "total width")
            if not 0 < k < d:
                continue
            count += 1
            ranks = [set() for _ in range(d)]
            for p, r in enumerate(widths):
                for j in range(1, r + 1):
                    ranks[(p + j - 1) % d].add(j)
            check(all(len(row) == k for row in ranks), "coverage or repeated rank")
            excess = sum(max(0, r - k) for r in widths)
            check(excess == sum(j > k for row in ranks for j in row), "excess")
            if excess == 1:
                swaps += 1
                p = widths.index(k + 1)
                check(widths[(p + 1) % d] == k - 1, "wrong transposition")
                for x, row in enumerate(ranks):
                    target = set(range(1, k + 1))
                    if x == (p + k) % d:
                        target = (target - {k}) | {k + 1}
                    check(row == target, "wrong rank at a transposition")
    check(swaps == d * (d - 1), "transposition count")
    print(f"d={d}  interior terms={count}  transpositions={swaps}")


if __name__ == "__main__":
    for dimension in range(3, 10):
        verify(dimension)
    for dimension in range(2, 9):
        verify_intervals(dimension)
