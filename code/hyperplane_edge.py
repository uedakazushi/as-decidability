"""Exact cubic test for a promised hyperplane edge (pp-cubic).

R lists independent rows in lexicographic tensor coordinates. z and zp
are the annihilators of the chosen point hyperplane and its image.
Inputs are rational. The caller must check the first-edge hypotheses of
pp-single (including both point projections and absence of rank one).
The answer concerns extensions with the specified outer semistability.
Run this file with SymPy for the independent Jacobi examples.
"""
from itertools import combinations
from math import comb

from sympy import Matrix, Rational, eye, kronecker_product as tensor


def rational_matrix(a):
    a = Matrix(a)
    if not all(x.is_Rational for x in a):
        raise ValueError("rational entries required")
    return a


def cubic_test(R, z, zp):
    """Return (extension_exists, sigma, overlap_dimension) under the promises."""
    R, z, zp = map(rational_matrix, (R, z, zp))
    d = z.rows
    if d < 4 or z.shape != (d, 1) or zp.shape != (d, 1):
        raise ValueError("expected two d-dimensional columns with d >= 4")
    if R.shape != (comb(d, 2), d * d) or R.rank() != R.rows:
        raise ValueError("expected independent rows of the relation space")
    quotient = Matrix.hstack(*R.nullspace()).T
    I = eye(d)
    left = quotient * tensor(z, I)
    right = quotient * tensor(I, zp)
    sigma, params = right.gauss_jordan_solve(left)
    if params.rows or not sigma.det() or sigma * zp != z:
        raise ValueError("the indicated normal lines fail the hypotheses")
    # Column images of the relations in the common letter space.
    relations = tensor(I, sigma) * R.T
    both = tensor(relations, I).row_join(tensor(I, relations))
    h = both.cols - both.to_DM().rank()
    return h == comb(d, 3), sigma, h


def examples():
    for d in range(4, 8):
        I = eye(d)
        # Change the second basis, including a nontrivial change of z'.
        g = I.copy()
        g[1, 0] = Rational(2, 3)
        g[2, 3] = -1
        z = I[:, 0]
        for broken in (False, True):
            # [e1,e2] = e1 and optionally [e2,e3] = e2.
            # The Jacobi sum on (e1,e2,e3) is 0 or -e1.
            rows = []
            for i, j in combinations(range(d), 2):
                x, y = I[:, i], I[:, j]
                rel = tensor(x, y) - tensor(y, x)
                if (i, j) == (1, 2) or (broken and (i, j) == (2, 3)):
                    rel -= tensor(z, x)
                rows.append((tensor(I, g) * rel).T)
            ok, sigma, h = cubic_test(Matrix.vstack(*rows), z, g * z)
            assert sigma * g == I
            assert ok == (not broken) and h == comb(d, 3) - int(broken)
            print(f"d={d} Jacobi={not broken} h={h} accepted={ok}")


if __name__ == "__main__":
    examples()
