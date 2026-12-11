#!/usr/bin/env python3
"""Exact center-rank certificates for stationary ribbon duals with d != 0.

After W -> W/d it suffices to use D_1.  Under independent central images,
the argument in ribbon-nonzero-center.tex forces the Nakayama lift to be
(A, det A), A in O(3).  This script checks all six resulting trace strata,
including the entire r != 0,-1 locus by nonvanishing maximal minors.  It
then verifies the universal block identities and kernels excluding pairing
rank six.  These are rational symbolic identities, not parameter samples.

as-decidability, 2026-12-12 / v0.34.
"""

import argparse
import hashlib
from itertools import combinations, permutations
import json
from pathlib import Path

import sympy as sp

from verify_ribbon_dual_presentation import RibbonNormalForms, add


MODEL = RibbonNormalForms((1,))
BASES = {n: MODEL.basis(n) for n in range(5)}
R = sp.Symbol('r', nonzero=True)
A, B, C, D = sp.symbols('A B C D')
COEFFICIENTS = (A, B, C, D)
NAMES2 = ('XY', 'XZ', 'XW', 'h', 'YZ', 'YW', 'ZW', 's')
NAMES4 = ('hXY', 'hXZ', 'hXW', 'XYZW', 'sXY', 'sXZ', 'sXW',
          'h2', 'hYZ', 'hYW', 'hZW', 'hs', 'sYZ', 'sYW', 'sZW', 's2')


def coordinate(polynomial):
    value = MODEL.reduce(polynomial)
    return sp.Matrix([value.get(word, 0) for word in BASES[4]])


def functional(**coefficients):
    return sp.Matrix([coefficients.get(name, 0) for name in NAMES4])


def trace_matrix(nakayama):
    rows = []
    for letter in range(4):
        for word in BASES[3]:
            polynomial = {(letter,)+word: sp.Integer(1)}
            for target_letter in range(4):
                target = word+(target_letter,)
                polynomial[target] = (polynomial.get(target, 0)
                                      - nakayama[target_letter, letter])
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


def trace_certificate(name, nakayama, functionals, distinguished,
                      expected_minor, clear_r=False, columns=None):
    equations = trace_matrix(nakayama)
    solutions = sp.Matrix.hstack(*functionals)
    zero(equations*solutions)
    independent = solutions.extract([NAMES4.index(i) for i in distinguished],
                                    list(range(len(functionals))))
    assert independent.det() == 1
    polynomial_equations = simplify_matrix(R*equations) if clear_r else equations
    rows = list(polynomial_equations.T.rref()[1])
    if columns is None:
        columns = list(polynomial_equations.rref()[1])
    assert len(rows) == len(columns) == 16-len(functionals)
    determinant = sp.factor(polynomial_equations.extract(rows, columns).det())
    assert sp.factor(determinant-expected_minor) == 0
    value = sum((coefficient*vector for coefficient, vector in
                 zip(COEFFICIENTS, functionals)), sp.zeros(16, 1))
    return pairing(value), {
        'name': name, 'trace_equation_shape': [48, 16],
        'solution_dimension': len(functionals),
        'nonzero_minor_rows_zero_based': rows,
        'nonzero_minor_columns_zero_based': columns,
        'nonzero_minor_determinant': str(determinant),
        'equations_multiplied_by_r': clear_r,
        'solution_independence_minor_rows': distinguished,
        'solution_independence_minor_determinant': 1,
        'solution_basis': [{NAMES4[i]: str(sp.factor(v))
                            for i, v in enumerate(vector) if v != 0}
                           for vector in functionals],
    }


def center_rank_at_most_one(matrix):
    for i, j in combinations(range(8), 2):
        assert sp.factor(matrix[3, i]*matrix[7, j]
                         - matrix[3, j]*matrix[7, i]) == 0


def check_block_diagonal(matrix, blocks):
    membership = {i: j for j, block in enumerate(blocks) for i in block}
    assert sorted(membership) == list(range(8))
    for i in range(8):
        for j in range(8):
            if membership[i] != membership[j]:
                assert sp.factor(matrix[i, j]) == 0


def check_orientation_identity():
    h = (1, 1)
    omega = {(1, 1, 1): 1, (0, 1, 2): -2}
    phi = [{(0, 1): 1}, {(0, 2): 2, h: 1}, {(1, 2): 1}]
    for letter in range(3):
        assert not MODEL.reduce(add(
            {h+word: coefficient for word, coefficient in phi[letter].items()},
            {word+(letter,): -coefficient for word, coefficient in omega.items()}))
        assert not MODEL.reduce(add(
            {(letter,)+word: coefficient for word, coefficient in omega.items()},
            {word+(letter,): -coefficient for word, coefficient in omega.items()}))
    alternating = {}
    for permutation in permutations(range(3)):
        inversions = sum(permutation[i] > permutation[j]
                         for i in range(3) for j in range(i+1, 3))
        alternating[permutation] = (-1)**inversions
    assert not MODEL.reduce(add(omega,
        {word: sp.Rational(coefficient, 3) for word, coefficient in alternating.items()}))


def compute_certificate():
    check_orientation_identity()
    q = sp.Matrix([[0, 0, -sp.Rational(1, 2)], [0, 1, 0],
                   [-sp.Rational(1, 2), 0, 0]])
    unipotent = sp.Matrix([[1, 2, 1], [0, 1, 1], [0, 0, 1]])
    assert unipotent.T*q*unipotent == q
    rho = R/(R+1)
    tau = (R-1)/(2*(R+1))
    f = functional
    cases = [
        ('semisimple_generic_plus', sp.diag(R, 1, 1/R, 1),
         [f(h2=1, hXZ=-rho, XYZW=rho/2, hYW=tau),
          f(hs=1, sXZ=-rho, sYW=tau), f(s2=1)],
         ['h2', 'hs', 's2'], -16*R**15*(R+1)**5, True,
         [0, 1, 2, 3, 4, 5, 6, 8, 9, 10, 12, 13, 14]),
        ('semisimple_generic_minus', sp.diag(R, -1, 1/R, -1),
         [f(hYW=1, XYZW=rho), f(sYW=1)],
         ['hYW', 'sYW'], 16*R**15*(R+1)**6, True, None),
        ('semisimple_r_minus_one_plus', sp.diag(-1, 1, -1, 1),
         [f(hXZ=-1, XYZW=sp.Rational(1, 2), hYW=1),
          f(sXZ=-1, sYW=1), f(s2=1)],
         ['hYW', 'sYW', 's2'], -64, False, None),
        ('semisimple_r_minus_one_minus', -sp.eye(4),
         [f(XYZW=1), f(sXW=1), f(sYW=1), f(sZW=1)],
         ['XYZW', 'sXW', 'sYW', 'sZW'], 16, False, None),
        ('unipotent_plus', sp.diag(unipotent, sp.ones(1)),
         [f(h2=1, hXZ=-sp.Rational(1, 2), XYZW=sp.Rational(1, 4),
            hYZ=-sp.Rational(1, 2), hZW=sp.Rational(1, 4)),
          f(hs=1, sXZ=-sp.Rational(1, 2),
            sYZ=-sp.Rational(1, 2), sZW=sp.Rational(1, 4)), f(s2=1)],
         ['h2', 'hs', 's2'], -32, False, None),
        ('unipotent_minus', sp.diag(-unipotent, -sp.ones(1)),
         [f(XYZW=1, hZW=1), f(sZW=1)],
         ['XYZW', 'sZW'], -32, False, None),
    ]
    matrices, checks = {}, []
    for name, nu, solutions, distinguished, minor, clear, columns in cases:
        zero(nu[:3, :3].T*q*nu[:3, :3]-q)
        assert nu[3, 3] == nu[:3, :3].det()
        matrix, report = trace_certificate(name, nu, solutions, distinguished,
                                           minor, clear, columns)
        matrices[name] = matrix
        checks.append(report)
        if name.endswith('minus'):
            center_rank_at_most_one(matrix)

    blocks = ([0, 2, 4, 6], [1, 3, 5, 7])
    matrix = matrices['semisimple_generic_plus']
    check_block_diagonal(matrix, blocks)
    first = matrix.extract(blocks[0], blocks[0])
    last = matrix.extract(blocks[1], blocks[1])
    k = rho*sp.Matrix([[-A, A/2], [A/2, -A/2+B]])
    zero(first-sp.BlockMatrix([[sp.zeros(2), k], [k/R, sp.zeros(2)]]).as_explicit())
    assert sp.factor(k.det()-rho**2*A*(A-4*B)/4) == 0
    assert sp.factor(last.det()-R*A*(A-4*B)*(A*C-B**2)/(4*(R+1)**2)) == 0
    zero(last[1, :]-sp.Matrix([[-rho*A, A, tau*A, B]]))
    zero(last[3, :]-sp.Matrix([[-rho*B, B, tau*B, C]]))

    matrix = matrices['semisimple_r_minus_one_plus']
    check_block_diagonal(matrix, blocks)
    first = matrix.extract(blocks[0], blocks[0])
    last = matrix.extract(blocks[1], blocks[1])
    k = sp.Matrix([[-A, A/2], [A/2, -A/2+B]])
    zero(first-sp.BlockMatrix([[sp.zeros(2), k], [-k, sp.zeros(2)]]).as_explicit())
    assert sp.factor(k.det()-A*(A-4*B)/4) == 0
    zero(last-sp.Matrix([[A, -A, -A/2, -B], [-A, 0, A, 0],
                         [-A/2, A, 0, B], [-B, 0, B, C]]))
    assert last.det() == 0
    assert last.extract([0, 1, 3], [0, 1, 3]).det() == -A**2*C

    matrix = matrices['unipotent_plus']
    assert sp.factor(matrix.det()-A**3*(A-4*B)**3*(A*C-B**2)/4096) == 0
    row = sp.Matrix([[0, -sp.Rational(1, 2), 0, 1,
                      -sp.Rational(1, 2), 0, sp.Rational(1, 4), 0]])
    zero(matrix[3, :]-A*row-B*sp.eye(8)[7, :])
    zero(matrix[7, :]-B*row-C*sp.eye(8)[7, :])
    kernel_zero = sp.Matrix.hstack(sp.eye(8)[:, 0],
                                  2*sp.eye(8)[:, 1]+sp.eye(8)[:, 3],
                                  -sp.eye(8)[:, 1]+sp.eye(8)[:, 4])
    kernel_four = sp.Matrix.hstack(sp.eye(8)[:, 0]+2*sp.eye(8)[:, 2],
                                  2*sp.eye(8)[:, 1]+sp.eye(8)[:, 3]+2*sp.eye(8)[:, 5],
                                  sp.eye(8)[:, 4]+2*sp.eye(8)[:, 6])
    assert kernel_zero.rank() == kernel_four.rank() == 3
    zero(matrix.subs(A, 0)*kernel_zero)
    zero(matrix.subs(A, 4*B)*kernel_four)
    return {
        'date': '2026-12-12', 'version': 'v0.34', 'normalized_parameter': 'd=1',
        'degree_two_basis': list(NAMES2), 'degree_four_basis': list(NAMES4),
        'orientation_identity': 'h*phi(u)=Omega*u; Omega=-Alt(X,Y,Z)/3',
        'all_six_twisted_trace_strata': checks,
        'generic_plus_center_independence': 'A*C-B^2 != 0',
        'generic_plus_block_determinants': [
            'rho^2*A*(A-4*B)/4',
            'r*A*(A-4*B)*(A*C-B^2)/(4*(r+1)^2)'],
        'generic_plus_rank_if_center_independent': '8 or <=5',
        'special_plus_center_independence': 'A*C != 0',
        'special_plus_rank_if_center_independent': [5, 7],
        'unipotent_plus_determinant': 'A^3*(A-4*B)^3*(A*C-B^2)/4096',
        'unipotent_plus_kernel_when_A_zero': ['XY', '2*XZ+h', '-XZ+YZ'],
        'unipotent_plus_kernel_when_A_four_B':
            ['XY+2*XW', '2*XZ+h+2*YW', 'YZ+2*ZW'],
        'minus_strata_center_row_rank_at_most_one': True,
        'degree_five_vanishing_not_used': True,
        'scope': 'Stationary ordinary graded d!=0 center-image rank bound only.',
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
    print('PASS: all six nonzero-d trace strata and center-image rank obstruction')
    print('certificate SHA-256:', digest)


if __name__ == '__main__':
    main()
