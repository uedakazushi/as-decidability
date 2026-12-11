#!/usr/bin/env python3
"""Exact recognition over C from six rational relations of A (ccir-four-commutators).

Input is a JSON 6 by 16 array, tensor slots 00,01,...,33.  Entries must be
integers or rational strings.  Only ordinary graded algebras are handled.
"""
import argparse
from fractions import Fraction
from itertools import permutations
import json
from pathlib import Path

from flint import fmpq_mat
import sympy as sp


def read_scalar(x):
    if type(x) not in (str, int):
        raise ValueError("use integers or rational strings")
    return sp.Rational(str(Fraction(x)))


def in_scope(rows):
    x = sp.symbols("x:4")
    syms = sp.Matrix([(sp.Matrix(4, 4, list(r)) + sp.Matrix(4, 4, list(r)).T)
                      .reshape(1, 16).tolist()[0] for r in rows.tolist()])
    q = syms.rowspace()
    if len(q) != 3:
        return len(q), len(q) <= 2
    forms = [sp.Poly(sum(a*x[i//4]*x[i%4] for i, a in enumerate(r)),
                     *x, domain=sp.QQ) for r in q]
    return 3, forms[0].gcd(forms[1]).gcd(forms[2]).total_degree() == 1


def components(relations):
    """Full word quotients through degree four. Stop at first wrong dimension."""
    data = [([0], None), (list(range(4)), None)]
    for n, want in [(2, 6), (3, 4), (4, 1)]:
        size = 4**n
        rows = []
        for i in range(n-1):
            stride = 4**(n-2-i)
            for p in range(4**i):
                for q in range(stride):
                    for r in relations:
                        row = [0]*size
                        for j, c in enumerate(r):
                            row[(16*p+j)*stride+q] = c
                        rows.append(row)
        mat, rank = fmpq_mat(rows).rref()
        piv = [next(j for j in range(size) if mat[i, j]) for i in range(rank)]
        free = sorted(set(range(size)).difference(piv))
        if len(free) != want:
            data.append((free, None))
            break
        red = [[int(j == k) for k in free] for j in range(size)]
        for i, j in enumerate(piv):
            red[j] = [-mat[i, k] for k in free]
        data.append((free, red))
    return data


def bad_flag(mult):
    # u_i=1, v_i=0, v_j=1 cover Fl(1,2;4).  No assumption of rational points.
    mat = sp.Matrix([[sp.Rational(str(a)) for a in row] for row in mult])
    xs = sp.symbols("w:5")
    for i, j in permutations(range(4), 2):
        it = iter(xs)
        u = [1 if k == i else next(it) for k in range(4)]
        v = [0 if k == i else 1 if k == j else next(it) for k in range(4)]
        eq = []
        for a, b in [(u, u), (u, v), (v, u)]:
            eq.extend(sp.Matrix([[x*y for x in a for y in b]])*mat)
        if not sp.groebner(eq, *xs, order="grevlex", domain=sp.QQ).contains(sp.S.One):
            return [i, j]
    return None


def degree_four(rows):
    mat = []
    for i in range(3):
        stride = 4**(2-i)
        for p in range(4**i):
            for q in range(stride):
                for rel in rows:
                    row = [0]*256
                    for j, x in enumerate(rel):
                        row[(16*p+j)*stride+q] = x
                    mat.append(row)
    return 256 - fmpq_mat(mat).rank()



def recognize(array, *, with_flags=False):
    if not isinstance(array, list) or len(array) != 6 or any(
            not isinstance(r, list) or len(r) != 16 for r in array):
        raise ValueError("expected 6 rows of 16 coefficients")
    rows = sp.Matrix([[read_scalar(x) for x in r] for r in array])
    if rows.rank() != 6:
        raise ValueError("six independent relations required")
    rank, ok = in_scope(rows)
    out = {"symmetric_rank": rank, "in_scope": ok}
    if not ok:
        return out
    rels = [[str(x) for x in v] for v in rows.nullspace()]
    data = components(rels)
    dims = [len(free) for free, _ in data]
    out.update(dimensions=dims, standard_AS4=False)
    if dims != [1, 4, 6, 4, 1]:
        return out
    det = [fmpq_mat([[data[4][1][a*4**(4-i)+b][0] for b in data[4-i][0]]
                     for a in data[i][0]]).det() for i in (1, 2, 3)]
    out["pairing_determinants"] = list(map(str, det))
    if all(det):
        dim = degree_four([[str(x) for x in r] for r in rows.tolist()])
        out.update(dim_A4=dim, off_diagonal_tor_3_4=dim-35, standard_AS4=dim == 35)
        if with_flags:
            flag = bad_flag(data[2][1])
            out["bad_flag_chart"] = flag
            if (flag is None) != (dim == 35):
                raise ArithmeticError("flag and degree-four tests disagree")
    return out


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("relations", type=Path)
    parser.add_argument("--flags", action="store_true",
                        help="also test the annihilator flag by exact elimination")
    args = parser.parse_args()
    print(json.dumps(recognize(json.loads(args.relations.read_text()), with_flags=args.flags), indent=2))
