"""Exact checks for col-polynomial-cutoff, sw-count pl-finite, ft-sharp and nl-central."""
from fractions import Fraction
from itertools import product
from math import comb, factorial, gcd, prod

import sympy as sy


def check_interpolation(d):
    q = d - 2
    u = d * d // 4
    step = (5 * (d + 2) * u + 1) // 2
    nodes = [2 + step * i * i for i in range(q + 1)]
    weights = [prod(Fraction(-d - y, x - y) for y in nodes if y != x)
               for x in nodes]
    for i, value in enumerate(weights[1:], 1):
        assert value / weights[0] == Fraction(
            (-1)**i * 2 * (d + 2) * factorial(q)**2,
            (nodes[i] + d) * factorial(q - i) * factorial(q + i))
    assert sum(weights) == 1
    assert weights[0] + u * sum(weights[1::2]) > 0
    for r in range(2, d):
        assert sum(c * Fraction(comb(x + 2*d - 1 - r, 2*d - 1),
                                comb(x + d - 1, d + 1))
                   for x, c in zip(nodes, weights)) == 0
    n = d // 2
    for width in range(2, 2*d + 1):
        assert sum(a * (width-a) * comb(a+n-1, n-1)
                   * comb(width-a+d-n-1, d-n-1)
                   for a in range(width+1)) == u * comb(width+d-1, d+1)
    assert comb(d, 2) * comb(d+1, 2) - d*d + 1 == (d*d-1)*(d*d-4)//4
    assert d * comb(d, 2) - comb(d, 3) == d*(d*d-1)//3


def check_swaps():
    for width in range(2, 11):
        for word in product((0, 1), repeat=width):
            seq = list(word)
            b = sum(seq)
            a = width - b
            counts = [0] * (width - 1)
            while 1 in (seq[i] - seq[i+1] for i in range(width - 1)):
                i = next(i for i in range(width - 1) if seq[i] > seq[i+1])
                seq[i], seq[i+1] = seq[i+1], seq[i]
                counts[i] += 1
            limits = [min(j, a) - max(0, j-b) for j in range(1, width)]
            assert all(x <= y for x, y in zip(counts, limits))
            assert sum(limits) == a*b
            if word == (1,)*b + (0,)*a:
                assert counts == limits


def check_intervals():
    # A basis jump at level j on a residue class mod gcd(d,j).
    # Every interval-growing order has the same total weight.
    for d in range(3, 11):
        for start in range(d):
            for steps in product((-1, 1), repeat=d-2):
                left = right = start
                order = [start]
                for sign in steps:
                    if sign < 0:
                        left = (left-1) % d
                        order.append(left)
                    else:
                        right = (right+1) % d
                        order.append(right)
                order.append((right+1) % d)
                assert sorted(order) == list(range(d))
                for j in range(1, d):
                    g = gcd(d, j)
                    for c in range(g):
                        assert sum(j - d*(k < j) for k, i in enumerate(order)
                                   if i % g == c) == 0
    for d in range(3, 33):
        h = d - 1
        a3 = d**3 - 2*d*comb(d, 2) + comb(d, 3)
        b3 = a3 - comb(d+1, 2)
        assert b3 - h**3 + 2*h*comb(h, 2) == comb(h, 3)


def check_cyclic_seam():
    # Rotation on two factors is transposition. Start with a skew form,
    # then undo the correction for distinct reciprocal eigenvalues.
    t = sy.Symbol("t", real=True)
    p = sy.Matrix([[2, t], [0, sy.Rational(1, 2)]])
    u = sy.Matrix([[0, 1], [-1, 0]])
    w = u * p.inv().T
    nu = p**2
    assert p * w * p.T == w
    assert w.T == -w * nu.T
    # A commuting unipotent direction at repeated eigenvalues.
    p = sy.Matrix([[1, t], [0, 1]])
    w = u * p.inv().T
    assert p * w * p.T == w and w.T == -w * (p**2).T
    z = sy.Symbol("z", nonzero=True)
    g = sy.diag(z, 1/z)
    assert (g * w * g.T).subs(z, 0) == u
    assert (g * (p**2) * g.inv()).subs(z, 0) == sy.eye(2)


if __name__ == "__main__":
    for dimension in range(2, 33):
        check_interpolation(dimension)
    check_swaps()
    check_intervals()
    check_cyclic_seam()
    print("OK: d=2..32, words 2..10, interval orders 3..10, two cyclic twists")
