#!/usr/bin/env python3
"""Exact Nakayama trace certificates for the commutative ribbon dual D_0.

Checks every semisimple and nonsemisimple O(3) trace table used to exclude
center-image rank two when a quadratic quotient has perfect 14641 top
pairings through degree four.  No degree-five vanishing is assumed.  All free
parameters are indeterminates over QQ; the r=-1 stratum is checked separately.
The proof that these O(3) forms exhaust the possibilities, and the degree-four
polynomial quotient contradiction, are in ribbon-frobenius-center.tex.

as-decidability, 2026-12-11 / v0.33.
"""

import argparse
import hashlib
from itertools import combinations
import json
from pathlib import Path

import sympy as sp

from verify_ribbon_dual_presentation import RibbonNormalForms


MODEL = RibbonNormalForms((0,))
BASES = {n: MODEL.basis(n) for n in range(5)}
R = sp.Symbol('r', nonzero=True)
A, B, C, D = sp.symbols('A B C D')
COEFFICIENTS = (A, B, C, D)
NAMES4 = ('hXY', 'hXZ', 'hXW', 'XYZW', 'sXY', 'sXZ', 'sXW',
          'h2', 'hYZ', 'hYW', 'hZW', 'hs', 'sYZ', 'sYW', 'sZW', 's2')
INDEX2 = {'XY': 0, 'XZ': 1, 'XW': 2, 'h': 3,
          'YZ': 4, 'YW': 5, 'ZW': 6, 's': 7}


def coordinate(polynomial):
    value = MODEL.reduce(polynomial)
    return sp.Matrix([value.get(word, 0) for word in BASES[4]])


def functional(**coefficients):
    return sp.Matrix([coefficients.get(name, 0) for name in NAMES4])


def trace_matrix(nakayama):
    rows = []
    for a in range(4):
        for word in BASES[3]:
            polynomial = {(a,)+word: sp.Integer(1)}
            for c in range(4):
                target = word+(c,)
                polynomial[target] = polynomial.get(target, 0)-nakayama[c, a]
            rows.append(list(coordinate(polynomial)))
    return sp.Matrix(rows)


PRODUCTS2 = [[coordinate({left+right: 1}) for right in BASES[2]]
             for left in BASES[2]]


def pairing(value):
    return sp.Matrix(8, 8, lambda i, j: sp.expand(value.dot(PRODUCTS2[i][j])))


def simplify_matrix(matrix):
    return matrix.applyfunc(sp.factor)


def zero(matrix):
    assert simplify_matrix(matrix) == sp.zeros(*matrix.shape)


def trace_certificate(name, nakayama, functionals, expected_minor=None, clear_r=False):
    equations = trace_matrix(nakayama)
    solutions = sp.Matrix.hstack(*functionals)
    zero(equations*solutions)
    # The indicated independent columns have coefficients 1 or -2 in
    # distinguished coordinates, so their independence does not specialize.
    assert solutions.rank() == len(functionals)
    polynomial_equations = simplify_matrix(R*equations) if clear_r else equations
    rows = list(polynomial_equations.T.rref()[1])
    columns = list(polynomial_equations.rref()[1])
    assert len(rows) == len(columns) == 16-len(functionals)
    determinant = sp.factor(polynomial_equations.extract(rows, columns).det())
    if expected_minor is not None:
        assert sp.factor(determinant-expected_minor) == 0
    else:
        assert determinant != 0 and not determinant.free_symbols
    value = sum((coefficient*vector for coefficient, vector in
                 zip(COEFFICIENTS, functionals)), sp.zeros(16, 1))
    return pairing(value), {
        'name': name, 'trace_equation_shape': [48, 16],
        'solution_dimension': len(functionals),
        'nonzero_minor_rows_zero_based': rows,
        'nonzero_minor_columns_zero_based': columns,
        'nonzero_minor_determinant': str(determinant),
        'equations_multiplied_by_r': clear_r,
        'solution_basis': [{NAMES4[i]: str(sp.factor(v))
                            for i, v in enumerate(vector) if v != 0}
                           for vector in functionals],
    }


def center_rank_at_most_one(matrix):
    for i, j in combinations(range(8), 2):
        assert sp.factor(matrix[3, i]*matrix[7, j]-matrix[3, j]*matrix[7, i]) == 0


def block_diagonal(matrix, blocks):
    membership = {i: j for j, block in enumerate(blocks) for i in block}
    assert sorted(membership) == list(range(8))
    for i in range(8):
        for j in range(8):
            if membership[i] != membership[j]:
                assert sp.factor(matrix[i, j]) == 0


def compute_certificate():
    q = sp.Matrix([[0, 0, -sp.Rational(1, 2)], [0, 1, 0],
                   [-sp.Rational(1, 2), 0, 0]])
    unipotent = sp.Matrix([[1, 2, 1], [0, 1, 1], [0, 0, 1]])
    assert unipotent.T*q*unipotent == q
    assert (unipotent-sp.eye(3)).rank() == 2
    assert (unipotent-sp.eye(3))**3 == sp.zeros(3)
    rho = R/(R+1)
    h_r = functional(h2=1, hXZ=-rho)
    k_r = functional(hs=1, sXZ=-rho)
    l_r = functional(hYW=1, XYZW=rho)
    generic_solutions = {
        (1, 1): [h_r, k_r, functional(s2=1)],
        (1, -1): [h_r],
        (-1, 1): [functional(s2=1)],
        (-1, -1): [l_r, functional(sYW=1)],
    }
    expected_minors = {
        (1, 1): -16*R**15*(R+1)**5,
        (1, -1): -64*R**18*(R+1)**4,
        (-1, 1): -32*R**17*(R+1)**5,
        (-1, -1): 16*R**15*(R+1)**6,
    }
    checks = []
    matrices = {}
    for (epsilon, eta), solutions in generic_solutions.items():
        nakayama = sp.diag(R, epsilon, 1/R, eta)
        zero(nakayama[:3, :3].T*q*nakayama[:3, :3]-q)
        matrix, report = trace_certificate(
            f'semisimple_generic_{epsilon}_{eta}', nakayama, solutions,
            expected_minors[epsilon, eta], clear_r=True)
        matrices['generic', epsilon, eta] = matrix
        checks.append(report)
        if (epsilon, eta) != (1, 1):
            center_rank_at_most_one(matrix)

    matrix = matrices['generic', 1, 1]
    blocks = ([0, 4], [2, 6], [5], [3, 1, 7])
    block_diagonal(matrix, blocks)
    first = matrix.extract(blocks[0], blocks[0])
    second = matrix.extract(blocks[1], blocks[1])
    last = matrix.extract(blocks[3], blocks[3])
    assert sp.factor(first.det()+rho*(1-rho)*A**2) == 0
    assert sp.factor(second.det()+rho*(1-rho)*B**2) == 0
    assert matrix[5, 5] == -B
    expected_last = sp.Matrix([[A, -rho*A, B], [-rho*A, rho*A, -rho*B],
                               [B, -rho*B, C]])
    zero(last-expected_last)
    assert sp.factor(last[:2, :2].det()-rho*(1-rho)*A**2) == 0
    # If A=0, B!=0, only a last row/column remains in this block: rank2.
    assert last.subs(A, 0)[:2, :2] == sp.zeros(2)
    assert sp.factor(last.subs(A, 0).extract([0, 2], [0, 2]).det()+B**2) == 0
    # If B=0, only a 2-block and the 3-block can contribute: rank<=5.
    assert second.subs(B, 0) == sp.zeros(2)

    special_solutions = {
        (1, 1): [functional(hXZ=1), functional(sXZ=1), functional(s2=1)],
        (1, -1): [functional(hXZ=1), functional(sXW=1), functional(sZW=1)],
        (-1, 1): [functional(sXY=1), functional(sXZ=1),
                  functional(sYZ=1), functional(s2=1)],
        (-1, -1): [functional(XYZW=1), functional(sXW=1),
                   functional(sYW=1), functional(sZW=1)],
    }
    for (epsilon, eta), solutions in special_solutions.items():
        matrix, report = trace_certificate(
            f'semisimple_r_minus_one_{epsilon}_{eta}',
            sp.diag(-1, epsilon, -1, eta), solutions)
        checks.append(report)
        matrices['special', epsilon, eta] = matrix
        if epsilon == -1:
            assert matrix[3, :] == sp.zeros(1, 8)

    matrix = matrices['special', 1, 1]
    block_diagonal(matrix, blocks)
    last = matrix.extract(blocks[3], blocks[3])
    assert last == sp.Matrix([[0, A, 0], [A, -A, B], [0, B, C]])
    assert last.det() == -A**2*C
    assert matrix[3, :] == sp.Matrix([[0, A, 0, 0, 0, 0, 0, 0]])
    assert matrix[7, :] == sp.Matrix([[0, B, 0, 0, 0, 0, 0, C]])
    assert matrix.extract(blocks[0], blocks[0]).det() == A**2
    assert matrix.extract(blocks[1], blocks[1]).det() == B**2
    assert matrix[5, 5] == 0

    exceptional = matrices['special', 1, -1]
    kernel = sp.Matrix.hstack(sp.eye(8)[:, 5], C*sp.eye(8)[:, 2]-B*sp.eye(8)[:, 6])
    zero(exceptional*kernel)
    zero(kernel.T*exceptional)
    for cross, coefficient in [(2, B), (6, C)]:
        indices = [0, 1, cross, 3, 4, 7]
        assert sp.factor(exceptional.extract(indices, indices).det()-A**4*coefficient**2) == 0
    # The two kernel polynomials vanish when X,Y,Z are set to zero,
    # so the quadratic quotient still maps onto k[W].
    assert all(any(letter != 3 for letter in BASES[2][i])
               for i in [2, 5, 6])
    # The exceptional Nakayama sends W to -W, hence the trace equation
    # for (W,W^3) reads 2*lambda(W^4)=0.  The polynomial quotient makes
    # W^4 nonzero; together with dim E4=1 this already contradicts the
    # top pairing, without any hypothesis on E5.
    exceptional_trace = trace_matrix(sp.diag(-1, 1, -1, -1))
    w_cubed_row = 3*len(BASES[3])+BASES[3].index((3, 3, 3))
    assert exceptional_trace[w_cubed_row, :] == 2*sp.eye(16)[15, :]

    h_u = functional(hXZ=1, h2=-2, hYZ=1)
    k_u = functional(sXZ=1, hs=-2, sYZ=1)
    l_u = functional(XYZW=1, hZW=1)
    unipotent_solutions = {
        (1, 1): [h_u, k_u, functional(s2=1)],
        (1, -1): [h_u],
        (-1, 1): [functional(s2=1)],
        (-1, -1): [l_u, functional(sZW=1)],
    }
    for (epsilon, eta), solutions in unipotent_solutions.items():
        nakayama = sp.diag(epsilon*unipotent, sp.Matrix([[eta]]))
        matrix, report = trace_certificate(
            f'unipotent_{epsilon}_{eta}', nakayama, solutions)
        checks.append(report)
        matrices['unipotent', epsilon, eta] = matrix
        if (epsilon, eta) != (1, 1):
            center_rank_at_most_one(matrix)

    matrix = matrices['unipotent', 1, 1]
    blocks_u = ([2, 5, 6], [0, 1, 3, 4, 7])
    block_diagonal(matrix, blocks_u)
    assert sp.factor(matrix.extract(blocks_u[0], blocks_u[0]).det()+2*B**3) == 0
    assert sp.factor(matrix.extract([0, 1, 3, 4], [0, 1, 3, 4]).det()+A**4) == 0
    last = matrix.extract(blocks_u[1], blocks_u[1])
    assert last.subs(A, 0)[:4, :4] == sp.zeros(4)
    assert last.subs(A, 0).extract([1, 4], [1, 4]).det() == -B**2
    assert matrix.subs(B, 0).extract(blocks_u[0], blocks_u[0]) == sp.zeros(3)

    return {
        'version': 'v0.33', 'date': '2026-12-11',
        'coefficient_fields': ['QQ(r), r!=0,-1', 'QQ[A,B,C,D]'],
        'degree_two_basis': ['XY', 'XZ', 'XW', 'h', 'YZ', 'YW', 'ZW', 's'],
        'degree_four_basis': list(NAMES4),
        'all_twelve_twisted_trace_strata': checks,
        'generic_plus_plus_block_determinants': [
            '-rho*(1-rho)*A^2', '-rho*(1-rho)*B^2', '-B',
            'upper-left minor rho*(1-rho)*A^2'],
        'special_plus_plus_center_independence': 'A*C != 0',
        'special_plus_plus_rank_if_center_independent': [5, 7],
        'exceptional_quadratic_kernel': ['YW', '(C*X-B*Z)*W'],
        'exceptional_six_minors': ['A^4*B^2', 'A^4*C^2'],
        'exceptional_surjection': 'D_0/(F) -> QQ[W]',
        'exceptional_top_contradiction': 'W^4 != 0 but 2*lambda(W^4)=0 and dim E4=1',
        'degree_five_vanishing_not_used': True,
        'unipotent_plus_plus_block_minors': ['-2*B^3', '-A^4'],
        'other_strata_center_row_rank_at_most_one': True,
        'scope': 'Ordinary graded D_0 only; no arbitrary indexed or d!=0 recognition.',
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--certificate-json', type=Path)
    args = parser.parse_args()
    result = compute_certificate()
    canonical = json.dumps(result, ensure_ascii=False, sort_keys=True, separators=(',', ':'))
    digest = hashlib.sha256(canonical.encode()).hexdigest()
    if args.certificate_json:
        args.certificate_json.parent.mkdir(parents=True, exist_ok=True)
        args.certificate_json.write_text(json.dumps(result, ensure_ascii=False,
                                                   sort_keys=True, indent=2)+'\n')
    print('PASS: all twelve Nakayama trace strata and the ribbon center-rank obstruction')
    print('certificate SHA-256:', digest)


if __name__ == '__main__':
    main()
