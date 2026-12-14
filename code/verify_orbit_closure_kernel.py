#!/usr/bin/env python3
"""Exact small checks of oc-rank and fob-order; not an AS cutoff search."""
from itertools import combinations_with_replacement, product
from math import comb
import sympy as sp


def coefficient_matrix(w, degree):
    entries = sp.symbols("a0:4 b0:4")
    left, right = sp.Matrix(2, 2, entries[:4]), sp.Matrix(2, 2, entries[4:])
    coordinates = list(left * w * right.T)
    monomials = list(combinations_with_replacement(range(4), degree))
    columns = [sp.Poly(sp.prod(coordinates[i] for i in m), *entries).as_dict()
               for m in monomials]
    rows = sorted(set().union(*(column.keys() for column in columns)))
    return sp.Matrix([[column.get(row, 0) for column in columns] for row in rows]), monomials


def evaluation_row(v, monomials):
    coordinates = list(v)
    return sp.Matrix([[sp.prod(coordinates[i] for i in m) for m in monomials]])


def main():
    count = 0
    for w in (sp.diag(1, 0), sp.eye(2)):
        coefficient, monomials = coefficient_matrix(w, 2)
        rank, kernel = coefficient.rank(), coefficient.nullspace()
        assert len(kernel) == (1 if w.rank() == 1 else 0)
        for entries in product((-1, 0, 1), repeat=4):
            if not any(entries):
                continue
            v = sp.Matrix(2, 2, entries)
            row = evaluation_row(v, monomials)
            expected = v.rank() <= w.rank()
            assert all((row * vector)[0] == 0 for vector in kernel) == expected
            if entries in ((1, 0, 0, 1), (1, 0, 0, 0), (0, 1, 1, 0)):
                assert (coefficient.col_join(row).rank() == rank) == expected
            count += 1
    coefficient, monomials = coefficient_matrix(sp.diag(1, 0), 1)
    assert not coefficient.nullspace()
    assert coefficient.col_join(evaluation_row(sp.eye(2), monomials)).rank() == coefficient.rank()
    bounds = {}
    for d in (3, 4):
        m = d * d - 1
        direct = 0
        for choices in product(range(m + 1), repeat=d):
            if all(choices[i] + m - choices[i - 1] == m for i in range(d)):
                direct += sp.prod(comb(m, j) for j in choices)
        value = sum(comb(m, j) ** d for j in range(m + 1))
        assert direct == value <= d * d * 2 ** (d**3 - d)
        bounds[d] = value
    assert bounds == {3: 739162, 4: 4854133484555664}
    print(f"Exact matrix orbit-closure checks: {count} nonzero targets passed.")
    print("Degree-one false positive detected; degree-two rank-one kernel is one-dimensional.")
    print(f"Cycle intersection coefficients: {bounds}")
    print("No AS cutoff search or general theorem has been computationally verified.")


if __name__ == "__main__":
    main()
