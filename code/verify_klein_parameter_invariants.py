#!/usr/bin/env python3
"""Separate every parameter of the Klein tensor family by exact invariants.

2026-12-10 / v0.13.  Reconstruct W(t) from the canonical tracked input.
Use I4 and p_k=tr((W gradient(I4)^T)^k), k=2,3,4.  Two exact resultants
exclude all off-diagonal coincidences on I4!=0.  A second invariant chart
separates the four I4=0 parameters.  No numerical samples, floating-point
ranks, cached output, or AS assumption enter the invariant calculation.
The paper supplies the tensor-line and cyclic-shift arguments for algebras.

Dependencies: SymPy, python-flint, and adjacent tracked family helpers.
"""

import argparse
import hashlib
from itertools import product
import json
from pathlib import Path
from time import perf_counter

from flint import fmpq, fmpq_poly
import sympy as sp

from verify_klein_family import family_input
from verify_klein_boundary_invariants import PERMUTATIONS, SIGNS


P_COEFFICIENTS = [
    -3746132230959835, 8664450056479071, -6028269253558542,
    984726821173536, 195721787001888]


def polynomial_expression(poly, variable):
    return sum(sp.Rational(str(c))*variable**i
               for i, c in enumerate(poly.coeffs()))


def flint_polynomial(poly):
    return fmpq_poly([
        fmpq(int(poly.nth(i).p), int(poly.nth(i).q))
        for i in range(max(0, poly.degree())+1)])


def epsilon_polynomial(values):
    """Full value and gradient on Klein support, using polynomial arithmetic."""
    zero = fmpq_poly([])
    invariant, gradient = zero, [zero for _ in range(256)]
    for p, q in product(PERMUTATIONS, repeat=2):
        r = tuple(i ^ p[i] ^ q[i] for i in range(4))
        if r not in SIGNS:
            continue
        indices = [64*i+16*p[i]+4*q[i]+r[i] for i in range(4)]
        sign = SIGNS[p]*SIGNS[q]*SIGNS[r]
        term = fmpq_poly([sign])
        for index in indices:
            term *= values[index]
        invariant += term
        for j in range(4):
            term = fmpq_poly([sign])
            for k in range(4):
                if k != j:
                    term *= values[indices[k]]
            gradient[indices[j]] += term
    assert sum((a*b for a, b in zip(values, gradient)), zero) == 4*invariant
    return invariant, gradient


def multiply(a, b):
    zero = fmpq_poly([])
    return [[sum((a[i][k]*b[k][j] for k in range(16)
                  if a[i][k] and b[k][j]), zero)
             for j in range(16)] for i in range(16)]


def transpose(a):
    return [list(row) for row in zip(*a)]


def trace(a):
    return sum((a[i][i] for i in range(16)), fmpq_poly([]))


def primitive(poly):
    result = poly.primitive()[1]
    return -result if result.LC() < 0 else result


def coefficient_hash(poly):
    raw = json.dumps([str(c) for c in poly.all_coeffs()], separators=(',', ':'))
    return hashlib.sha256(raw.encode()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--certificate-json', type=Path)
    args = parser.parse_args()
    started = perf_counter()
    t, u = sp.symbols('t u')
    tensor, _, _ = family_input(t)
    scale = sp.lcm([sp.denom(sp.cancel(value)) for value in tensor])
    assert sp.expand(scale-1621900*(3*t-5)*(159*t-142)) == 0
    values = [flint_polynomial(sp.Poly(sp.cancel(value*scale), t, domain=sp.QQ))
              for value in tensor]
    I, gradient = epsilon_polynomial(values)
    P = sp.Poly(sum(c*t**i for i, c in enumerate(P_COEFFICIENTS)), t)
    I_expression = polynomial_expression(I, t)
    assert sp.expand(I_expression-12799513894377000000*(3*t-5)**2
                     *(159*t-142)**3*P.as_expr()) == 0
    assert sp.gcd(P, P.diff()).degree() == 0
    assert sp.gcd(P, sp.Poly((3*t-5)*(159*t-142), t)).degree() == 0

    W = [values[16*i:16*i+16] for i in range(16)]
    G = [gradient[16*i:16*i+16] for i in range(16)]
    switch = [4*(i % 4)+i//4 for i in range(16)]
    swapped = lambda a: [[a[switch[i]][switch[j]] for j in range(16)]
                         for i in range(16)]
    expected_rotations = [W, swapped(W), transpose(W), swapped(transpose(W))]
    expected_gradients = [G, swapped(G), transpose(G), swapped(transpose(G))]
    for shift in range(4):
        rotated, rotated_gradient = [None]*256, [None]*256
        for word in product(range(4), repeat=4):
            old = sum(letter*4**(3-i) for i, letter in enumerate(word))
            new_word = word[shift:]+word[:shift]
            new = sum(letter*4**(3-i) for i, letter in enumerate(new_word))
            rotated[new], rotated_gradient[new] = values[old], gradient[old]
        assert [rotated[16*i:16*i+16] for i in range(16)] == expected_rotations[shift]
        assert [rotated_gradient[16*i:16*i+16] for i in range(16)] == expected_gradients[shift]

    C = multiply(W, transpose(G))
    powers, Ck, numerators = {}, C, {}
    for k in [2, 3, 4]:
        Ck = multiply(Ck, C)
        powers[k] = trace(Ck)
        raw = sp.cancel(polynomial_expression(powers[k], t)*P.as_expr()**k
                        / I_expression**k)
        N = sp.Poly(raw, t, domain=sp.QQ)
        assert N.degree() == 4*k and all(c.q == 1 for c in N.all_coeffs())
        assert sp.gcd(N, P).degree() == 0
        numerators[k] = N
    print('Polynomial invariants and all cyclic flattenings verified', flush=True)

    divided = {}
    for k, N in numerators.items():
        cross = sp.Poly(N.as_expr()*P.as_expr().subs(t, u)**k
                        -N.as_expr().subs(t, u)*P.as_expr()**k, t, u)
        divided[k] = primitive(cross.exquo(sp.Poly(t-u, t, u)))
        assert divided[k].degree(t) == 4*k-1
    # The generic degree of (J2,J3) is one; the third invariant removes
    # the finitely many possible exceptional coincidences.
    assert sp.gcd(divided[2], divided[3]).total_degree() == 0
    resultants = {}
    for k in [3, 4]:
        resultants[k] = primitive(sp.Poly(sp.resultant(
            divided[2].as_expr(), divided[k].as_expr(), t), u))
        assert resultants[k].degree() == {3: 154, 4: 210}[k]
        print(f'Resultant (2,{k}) degree {resultants[k].degree()} verified', flush=True)
    common = primitive(sp.gcd(resultants[3], resultants[4]))
    expected = sp.Poly(P.as_expr().subs(t, u)**20, u)
    assert common == primitive(expected)

    # On I=0 use K=p4/p2^2 directly; J4/J2^2 is its expression off I=0.
    N2, N3, N4 = (numerators[k] for k in [2, 3, 4])
    K = (N4*sp.invert((N2*N2).rem(P), P)).rem(P)
    basis = [sp.Poly(1, t, domain=sp.QQ)]
    for _ in range(3):
        basis.append((basis[-1]*K).rem(P))
    matrix = sp.Matrix(4, 4, lambda i, j: basis[j].nth(i))
    determinant = matrix.det()
    assert determinant != 0
    prime = 1009
    def residue(value):
        return int(value.p) % prime * pow(int(value.q) % prime, -1, prime) % prime
    reduced_matrix = matrix.applyfunc(residue)
    reduced_determinant = int(reduced_matrix.det()) % prime
    assert reduced_determinant == 753

    # L=I*p3/p2^2=P*N3/N2^2 is a regular invariant near P=0.
    # Its derivative is nonzero at all four roots because P is squarefree.
    assert sp.gcd((P.diff()*N3).rem(P), P).degree() == 0
    certificate = {
        'coefficient_field': 'QQ', 'input_scale': str(sp.factor(scale)),
        'I4_of_scaled_tensor': str(sp.factor(I_expression)),
        'P_coefficients_ascending': P_COEFFICIENTS,
        'invariants': {str(k): {'definition': f'tr(C^{k})/I4^{k}',
            'numerator_coefficients_ascending': [int(N.nth(i)) for i in range(N.degree()+1)],
            'denominator': f'P^{k}'} for k, N in numerators.items()},
        'cyclic_flattenings': ['W', 'Pswap*W*Pswap', 'transpose(W)',
                              'Pswap*transpose(W)*Pswap'],
        'resultants': {str(k): {'degree': r.degree(),
                     'primitive_coefficients_sha256': coefficient_hash(r)}
                     for k, r in resultants.items()},
        'resultant_gcd': 'P(u)^20',
        'generic_divided_cross_gcd_J2_J3': '1',
        'zero_chart': {'definition': 'tr(C^4)/tr(C^2)^2',
            'residue_mod_P': str(K.as_expr()),
            'power_basis_matrix_mod_1009': reduced_matrix.tolist(),
            'power_basis_determinant_mod_1009': reduced_determinant,
            'QQ_power_basis_determinant': str(determinant)},
        'tangent_chart_at_P_zero': 'I4*tr(C^3)/tr(C^2)^2',
        'scope': 'Exact invariant and resultant identities. The paper proves '
                 'global parameter separation, cyclic-shift compatibility, '
                 'and nonzero parameter tangent modulo the tensor orbit. '
                 'AS membership is not inferred from these invariants.'}
    # Convert SymPy integers in the small modular matrix to JSON integers.
    certificate['zero_chart']['power_basis_matrix_mod_1009'] = [
        [int(value) for value in row] for row in reduced_matrix.tolist()]
    canonical = json.dumps(certificate, sort_keys=True, separators=(',', ':'))
    digest = hashlib.sha256(canonical.encode()).hexdigest()
    if args.certificate_json:
        args.certificate_json.parent.mkdir(parents=True, exist_ok=True)
        args.certificate_json.write_text(json.dumps(certificate, indent=2)+'\n')
    print(json.dumps({'status': 'PASS', 'seconds': round(perf_counter()-started, 3),
        'resultant_degrees': [resultants[k].degree() for k in [3, 4]],
        'resultant_gcd': 'P(u)^20', 'zero_chart_determinant_mod_1009': 753,
        'certificate_sha256': digest}, indent=2))


if __name__ == '__main__':
    main()
