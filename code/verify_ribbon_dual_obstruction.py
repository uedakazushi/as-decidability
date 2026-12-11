#!/usr/bin/env python3
"""Exact identities for the stationary ribbon dual's normal-nilpotent obstruction.

The prime-ring argument and the exhaustion of indexed normal linear pairs
are proved in papers/sections/ribbon-dual-obstruction.tex.  This verifier
checks the universal PBW overlaps, central-polynomial identities, the
generic split Clifford matrix model, and the explicit annihilator example.
It does not decide Koszulity for arbitrary finite Frobenius quotients.

as-decidability, 2026-12-11 / v0.32.
"""

import argparse
from collections import defaultdict
import hashlib
from itertools import combinations, product
import json
from pathlib import Path

import sympy as sp

from verify_ribbon_dual_presentation import RibbonNormalForms, add, clean


D = sp.Symbol('d')
LETTERS = 'XYZW'


def scale(polynomial, coefficient):
    return clean({word: coefficient*value for word, value in polynomial.items()})


def multiply(*polynomials):
    result = {(): sp.Integer(1)}
    for polynomial in polynomials:
        value = defaultdict(lambda: sp.Integer(0))
        for left, a in result.items():
            for right, b in polynomial.items():
                value[left+right] += a*b
        result = clean(value)
    return result


def compute_certificate():
    algebra = RibbonNormalForms((D,))
    nf = algebra.reduce
    X, Y, Z, W = [{(i,): sp.Integer(1)} for i in range(4)]
    generators = [X, Y, Z, W]
    h, s = multiply(Y, Y), multiply(W, W)
    omega = add(multiply(Y, Y, Y), scale(multiply(X, Y, Z), -2))
    overlap_residuals = algebra.overlaps()
    assert len(overlap_residuals) == 12
    assert all(not residual for residual in overlap_residuals.values())
    overlaps = [''.join(LETTERS[a] for a in word) for word in overlap_residuals]
    for central in [h, s]:
        for a in generators:
            assert nf(add(multiply(central, a), scale(multiply(a, central), -1))) == {}
    for a in [X, Y, Z]:
        assert nf(add(multiply(omega, a), scale(multiply(a, omega), -1))) == {}
        # Clear the denominator in {W,a}=-d*a*Omega/h.
        assert nf(add(multiply(h, W, a), multiply(h, a, W),
                      scale(multiply(a, omega), D))) == {}
    assert nf(add(multiply(omega, omega), scale(multiply(h, h, h), -1))) == {}
    assert nf(add(multiply(W, omega), multiply(omega, W),
                  scale(multiply(h, h), D))) == {}
    # T=W+d*Omega/(2h).  Multiplying the claimed T^2 by 4h^2
    # reduces it to the following polynomial identity.
    assert nf(add(scale(multiply(h, W, omega), 2*D),
                  scale(multiply(h, omega, W), 2*D),
                  scale(multiply(omega, omega), D**2),
                  scale(multiply(h, h, h), D**2))) == {}

    J = sp.Matrix([[0, 1], [-1, 0]])
    A = sp.Matrix([[0, 1], [1, 0]])
    B = sp.diag(1, -1)
    gamma = [sp.kronecker_product(J, sp.eye(2)),
             sp.kronecker_product(A, sp.eye(2)),
             sp.kronecker_product(B, A), sp.kronecker_product(B, B)]
    for i in range(4):
        assert gamma[i]**2 == (-1 if i == 0 else 1)*sp.eye(4)
        for j in range(i):
            assert gamma[i]*gamma[j]+gamma[j]*gamma[i] == sp.zeros(4)
    matrices = []
    for subset in product(range(2), repeat=4):
        matrix = sp.eye(4)
        for i, exponent in enumerate(subset):
            if exponent:
                matrix = matrix*gamma[i]
        matrices.append(matrix)
    coordinates = sp.Matrix.hstack(*(sp.Matrix(list(matrix)) for matrix in matrices))
    determinant = coordinates.det()
    assert abs(determinant) == 65536
    gram = sp.Matrix(16, 16, lambda i, j: sp.trace(matrices[i]*matrices[j]))
    assert all(gram[i, j] == 0 for i in range(16) for j in range(16) if i != j)
    assert all(gram[i, i] in [4, -4] for i in range(16))

    stationary = RibbonNormalForms((0,))
    qnf = stationary.reduce
    alpha, beta, gamma_c, epsilon = sp.symbols('alpha beta gamma epsilon')
    ell = {(0,): alpha, (1,): beta, (2,): gamma_c, (3,): epsilon}
    assert qnf(add(multiply(ell, ell),
                   scale(h, -(beta**2-alpha*gamma_c)), scale(s, -epsilon**2))) == {}
    p, q, r, t = sp.symbols('p q r t')
    ell = {(0,): p**2, (1,): p*q, (2,): q**2}
    other = {(0,): r**2, (1,): r*t, (2,): t**2}
    assert qnf(multiply(ell, ell)) == qnf(multiply(other, other)) == {}
    pair = multiply(ell, other)
    assert qnf(add(multiply(pair, pair),
                   scale(multiply(h, pair), (p*t-q*r)**2))) == {}

    bad = multiply(X, Y)
    assert nf(bad) != {}
    assert nf(multiply(bad, bad)) == {}
    assert nf(multiply(bad, X)) == {}
    bad_left_multiple = nf(multiply(bad, Z, X))
    assert bad_left_multiple == nf(scale(multiply(h, bad), -1)) != {}

    words = list(product(range(4), repeat=2))
    primal = []
    for i, j in combinations(range(4), 2):
        primal.append({(i, j): 1, (j, i): -1})
    primal += [{(3, 3): 1}, {(0, 2): sp.Rational(1, 2),
                            (2, 0): sp.Rational(1, 2), (1, 1): -1}]
    dual = [add({word: 1}, scale(rhs, -1))
            for word, rhs in stationary.rules(0).items()]
    primal_matrix = sp.Matrix([[row.get(word, 0) for word in words] for row in primal])
    dual_matrix = sp.Matrix([[row.get(word, 0) for word in words] for row in dual])
    assert primal_matrix.rank() == dual_matrix.rank() == 8
    assert primal_matrix*dual_matrix.T == sp.zeros(8)

    exterior = RibbonNormalForms((0,), finite=True)
    hilbert = [len(exterior.basis(degree)) for degree in range(6)]
    assert hilbert == [1, 4, 6, 4, 1, 0]
    multiplication_ranks = []
    for degree in range(5):
        domain = exterior.basis(degree)
        codomain = exterior.basis(degree+2)
        columns = []
        for word in domain:
            value = exterior.reduce(multiply(bad, {word: 1}))
            columns.append([value.get(target, 0) for target in codomain])
        matrix = sp.Matrix(len(codomain), len(domain),
                           lambda i, j: columns[j][i])
        multiplication_ranks.append(matrix.rank())
    assert multiplication_ranks == [1, 2, 1, 0, 0]

    return {
        'date': '2026-12-11', 'version': 'v0.32',
        'universal_constant_parameter': 'd over QQ',
        'pbw_overlap_words': overlaps,
        'central_polynomial_basis_rank': 16,
        'centrality_h_s': True,
        'omega_central_in_ternary_part': True,
        'omega_squared': 'h^3',
        'W_omega_plus_omega_W': '-d*h^2',
        'localized_shift': 'T=W+d*Omega/(2*h)',
        'T_squared': 's-d^2*h/4',
        'clifford_gamma_square_signs': [-1, 1, 1, 1],
        'clifford_matrix_basis_determinant': int(determinant),
        'clifford_trace_gram_diagonal': [int(gram[i, i]) for i in range(16)],
        'stationary_primal_dual_orthogonality_ranks': [8, 8],
        'square_zero_conic_product_identity':
            '(ell*m)^2=-(p*t-q*r)^2*h*(ell*m)',
        'square_zero_non_normal_example': 'omega=X*Y',
        'right_annihilator_failure': 'omega*X=0; omega*Z*X=-h*X*Y != 0',
        'exterior_quotient_hilbert': hilbert,
        'exterior_omega_multiplication_ranks': multiplication_ranks,
        'scope': 'Identities only; primeness and normal-pair exhaustion are proved in the paper.',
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
        args.certificate_json.write_text(json.dumps(result, ensure_ascii=False, indent=2,
                                                   sort_keys=True)+'\n')
    print('PASS: stationary ribbon dual PBW, central Clifford model and annihilator obstruction')
    print('certificate SHA-256:', digest)


if __name__ == '__main__':
    main()
