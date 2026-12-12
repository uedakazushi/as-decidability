"""Exact checks of tt-unbounded and of the tensor differential in tt-component.

Run with Python 3 and SymPy. The ranges below are checks, not cutoff bounds.
"""
from itertools import combinations
from math import comb

from sympy import Matrix, QQ, Symbol, zeros
from sympy.matrices.normalforms import smith_normal_form


def check_paths(k, u):
    # Columns are the unquotiented words a x^j t_i y^(k-j) b.
    words = [(i, j) for i in range(2) for j in range(k + 1)]
    eye = Matrix.eye(len(words))
    v = {w: eye.row(index) for index, w in enumerate(words)}
    relations = [v[0, 0] - v[1, 0]]
    for i, coefficient in enumerate((1, u)):
        for j in range(k):
            relations.append(v[i, j] - coefficient * v[i, j + 1])
    relations.append(v[0, k])
    presentation = Matrix.vstack(*relations)
    smith = smith_normal_form(presentation, domain=QQ.poly_ring(u))
    diag = [entry.as_poly(u).monic().as_expr() for entry in smith.diagonal()]
    assert diag == [1] * (2 * k + 1) + [u**k], (k, diag)
    # Omit the relation at the first cut. The suffix quotient is free.
    assert abs(presentation[1:, :-1].det(method="domain-ge")) == 1
    tail = Matrix([0 if i == 0 else u ** (k - j) for i, j in words])
    assert presentation * tail == Matrix([-u**k] + [0] * (2 * k + 1))


def check_tensor(q):
    # Tensor q copies of [R -> R] with the common scalar -u^k removed.
    # Deletion signs are computed in the ordered subset basis.
    subsets = [list(combinations(range(q), j)) for j in range(q + 1)]
    previous = zeros(0, 1)
    for j in range(1, q + 1):
        rows = {s: i for i, s in enumerate(subsets[j - 1])}
        current = zeros(len(rows), len(subsets[j]))
        for column, subset in enumerate(subsets[j]):
            for p in range(j):
                face = subset[:p] + subset[p + 1:]
                current[rows[face], column] = (-1) ** p
        assert (previous * current).is_zero_matrix
        assert current.rank() == comb(q - 1, j - 1)
        previous = current


if __name__ == "__main__":
    for exponent in range(13):
        check_paths(exponent, Symbol("u"))
    for power in range(1, 9):
        check_tensor(power)
    print("tt-unbounded: k=0..12 Smith forms and suffix maps OK")
    print("tt-component: q=1..8 signed differentials and ranks OK")
