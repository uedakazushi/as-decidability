#!/usr/bin/env python3
"""Check the short sliding matrices on a cubic model, not a candidate in Q_d."""
from itertools import product
from math import comb
import sympy as sp


def check_projection():
    k, w, a, h = sp.symbols("k w a h")
    eqs = [k-w+a-h, -w+3*a-4*h, -w+9*a-16*h]
    assert sp.solve(eqs, (w, a, h)) == {w: 2*k, a: 2*k, h: k}
    # On a proper interval even the full set of internal edges falls short.
    assert (k-w+a-h).subs({w: 2*(k-1), a: 2*(k-3), h: k-4}).expand() == 0
    print("PASS projection ranks: 2k, 2k, k")


def check_coefficients():
    for k in range(4, 513):
        terms = [(0, k), (1, -2*(k-1)), (3, 2*(k-3)), (4, 4-k)]
        assert [sum(a*i**j for i, a in terms) for j in range(3)] == [0, 0, 12]
        for d in range(3, 15):
            u = k+4
            # The signed polynomial is (1-z)^2[k(1-z^2)+2z+4z^2].
            f = lambda i: comb(u-i+2*d-1, 2*d-1)
            assert sum(a*f(i) for i, a in terms) == (
                k*comb(u+2*d-4, 2*d-4)
                + k*comb(u+2*d-5, 2*d-4)
                + 2*comb(u+2*d-4, 2*d-3)
                + 4*comb(u+2*d-5, 2*d-3))
    print("PASS truncated component moments and Euler polynomials")


def check_cubic():
    eye = sp.eye
    kron = sp.kronecker_product
    # r0=xxy-2xyx+yxx, r1=xyy-2yxy+yyx
    rel = sp.Matrix([[0, 0], [1, 0], [-2, 0], [0, 1],
                     [1, 0], [0, -2], [0, 1], [0, 0]])
    quotient = sp.Matrix.hstack(*rel.T.nullspace()).T
    assert quotient.rank() == 6 and quotient*rel == sp.zeros(6, 2)
    for n in range(1, 4):
        m = 2**n
        outer = quotient if n == 3 else eye(m)
        rows = [outer.row_join(sp.zeros(outer.rows, (n-1)*m))]
        for j in range(1, n):
            row = sp.zeros(m, n*m)
            row[:, (j-1)*m:j*m] = eye(m)
            row[:, j*m:(j+1)*m] = -eye(m)
            rows.append(row)
        rows.append(sp.zeros(outer.rows, (n-1)*m).row_join(-outer))
        differential = sp.Matrix.vstack(*rows)
        if n < 3:
            assert differential.rank() == n*m
        else:
            chain = sp.Matrix.vstack(rel, rel, rel)
            assert differential*chain == sp.zeros(differential.rows, 2)
            assert differential.rank() == n*m-2
    left, right = kron(eye(2), rel), kron(rel, eye(2))
    matrix = left.row_join(-right)
    assert matrix.rank() == 7
    vec, = matrix.nullspace()
    assert vec[:4, :].reshape(2, 2).rank() == 2
    assert vec[4:, :].reshape(2, 2).rank() == 2
    print("PASS cubic kernel dimensions 0, 0, 2 and quartic ranks 2, 2")


def check_two_sides():
    # A scalar feasibility check for d=5, l=3 after the one-sided bounds.
    possible = []
    for g, p, q in product(range(1, 21), range(25), range(15)):
        if 5*abs(g-p) <= q and 3*q <= g+p:
            possible.append((g, p, q))
    count = 0
    for (g, p, q), (a, b, c) in product(possible, repeat=2):
        if p*c or q*b:
            continue
        assert p == g and a == b and q == c == 0
        assert 5*p*b > (q+g+p)*b+(c+a+b)*p
        count += 1
    assert count == 400
    print("PASS distance three, all", count, "remaining pairs excluded")


if __name__ == "__main__":
    check_projection()
    check_coefficients()
    check_cubic()
    check_two_sides()
