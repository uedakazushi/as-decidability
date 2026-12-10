#!/usr/bin/env python3
"""GL-invariant separation of the four non-Koszul Klein fibers (v0.12).

2026-12-10.  Let I be the degree-four contraction of four copies of a
4x4x4x4 tensor against four alternating volume forms, divided by 4!.
For the 01|23 flattening W, put G=gradient(I), C=W G^T, and J=tr(C^2)/I^2.
The paper proves that J depends only on the projective GL4^4 orbit and
is unchanged by exchanging the two pairs of tensor factors.

This verifier checks the actual dual-degree-four tensor line, computes
I,G,J exactly, compares optimized and unrestricted epsilon contractions,
and checks all covariance identities at an explicit nonmonomial change
of basis.  Four distinct residues of J modulo 1009 certify that its four
rational values differ.  Odd shifts are excluded by the degree-seven
Hilbert defects independently verified in verify_klein_boundary.py.
No point-configuration classification or restriction to monomial changes
of basis is used in the nonisomorphism theorem.
"""
import argparse
from fractions import Fraction
import hashlib
from itertools import permutations, product
import json
from pathlib import Path
from time import perf_counter

import sympy as sp
import verify_klein_boundary as boundary

PERMUTATIONS = list(permutations(range(4)))
SIGNS = {p: (-1)**sum(p[i] > p[j] for i in range(4) for j in range(i+1, 4))
         for p in PERMUTATIONS}
WORDS = list(product(range(4), repeat=4))
PARAMETERS = [sp.Rational(1, 2), sp.Rational(14, 25),
              sp.Rational(4, 3), sp.Rational(25, 21)]


def epsilon_contraction(w, klein=False):
    """Return I(W) and its full gradient, with exact Fraction arithmetic.

    Fixing the first epsilon permutation to the identity divides by 4!.
    In the Klein-supported case, the remaining fourth permutation is
    forced by xor.  Terms omitted this way have at least two zero factors,
    so both their value and every first derivative vanish.  The unrestricted
    implementation is also run on every input, and on a transformed tensor
    without Klein support.
    """
    values = [Fraction(int(value.p), int(value.q)) for value in w]
    if klein:
        assert all(not values[i] for i, word in enumerate(WORDS)
                   if word[0] ^ word[1] ^ word[2] ^ word[3])
    total = Fraction(0)
    gradient = [Fraction(0)]*256
    for p, q in product(PERMUTATIONS, repeat=2):
        if klein:
            r = tuple(i ^ p[i] ^ q[i] for i in range(4))
            choices = [r] if r in SIGNS else []
        else:
            choices = PERMUTATIONS
        for r in choices:
            addresses = [64*i+16*p[i]+4*q[i]+r[i] for i in range(4)]
            factors = [values[i] for i in addresses]
            zero = [i for i, value in enumerate(factors) if not value]
            if len(zero) > 1:
                continue
            sign = SIGNS[p]*SIGNS[q]*SIGNS[r]
            term = Fraction(sign)
            for value in factors:
                if value:
                    term *= value
            if zero:
                gradient[addresses[zero[0]]] += term
            else:
                total += term
                for i, value in zip(addresses, factors):
                    gradient[i] += term/value
    I = sp.Rational(total.numerator, total.denominator)
    G = sp.Matrix(16, 16, [sp.Rational(x.numerator, x.denominator) for x in gradient])
    assert sum(w[i]*G[i] for i in range(256)) == 4*I
    return I, G


def dual_tensor_line(w, relations):
    """Check W and W^T span E_{p,p+4}^* for p=0 and p=2."""
    dual = boundary.point.quadratic_dual(relations)
    basis, image = boundary.point.paths(dual, 4)
    dimensions = boundary.dimensions(basis, 4)
    assert dimensions == [[1, 4, 6, 4, 1]]*4
    scalars = []
    for p, expected in [(0, w), (2, w.T)]:
        actual = sp.Matrix([image(p, word)[0] if image(p, word).rows else 0
                            for word in WORDS])
        expected_vector = sp.Matrix(list(expected))
        index = next(i for i, value in enumerate(expected_vector) if value)
        scale = actual[index]/expected_vector[index]
        assert scale and actual == scale*expected_vector
        scalars.append(str(scale))
    return {'dual_dimensions_through_four': dimensions,
            'canonical_dual_tensor_scalars_relative_to_W_and_transpose': scalars}


def covariance_check(w):
    """Check the general matrix formulas outside the Klein-supported locus."""
    changes = [
        sp.Matrix([[1, 1, 0, 0], [0, 1, 1, 0], [0, 0, 1, 1], [0, 0, 0, 2]]),
        sp.Matrix([[1, 0, 0, 0], [1, 1, 0, 0], [0, 1, 1, 0], [1, 0, 1, 3]]),
        sp.Matrix([[1, 0, 1, 0], [0, 1, 0, 1], [0, 0, 1, 1], [0, 0, 0, 5]]),
        sp.Matrix([[1, 0, 0, 0], [1, 1, 0, 0], [0, 1, 1, 0], [0, 0, 1, 7]])]
    character = sp.prod(matrix.det() for matrix in changes)
    left = sp.kronecker_product(changes[0], changes[1])
    right = sp.kronecker_product(changes[2], changes[3])
    transformed = left*w*right.T
    assert any(transformed[i] for i, word in enumerate(WORDS)
               if word[0] ^ word[1] ^ word[2] ^ word[3])
    I, G = epsilon_contraction(w)
    new_I, new_G = epsilon_contraction(transformed)
    assert new_I == character*I
    assert new_G == character*left.inv().T*G*right.inv()
    C, new_C = w*G.T, transformed*new_G.T
    assert new_C == character*left*C*left.inv()
    assert sp.trace(new_C**2)/new_I**2 == sp.trace(C**2)/I**2
    return {'basis_changes': [[list(map(int, row)) for row in matrix.tolist()]
                              for matrix in changes],
            'determinant_character': int(character),
            'verified_identities': ['I_prime=chi*I',
                'G_prime=chi*L^(-T)*G*R^(-1)',
                'C_prime=chi*L*C*L^(-1)', 'J_prime=J']}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--certificate-json', type=Path)
    args = parser.parse_args()
    started = perf_counter()
    prime = 1009
    records, ratios, residues = [], [], []
    first_tensor = None
    for value in PARAMETERS:
        w, relations = boundary.input_at(value)
        line = dual_tensor_line(w, relations)
        I, G = epsilon_contraction(w, klein=True)
        unrestricted_I, unrestricted_G = epsilon_contraction(w)
        assert I == unrestricted_I and G == unrestricted_G
        assert I
        C = w*G.T
        trace_square = sp.trace(C**2)
        ratio = sp.cancel(trace_square/I**2)
        transpose_I, transpose_G = epsilon_contraction(w.T, klein=True)
        assert transpose_I == I and transpose_G == G.T
        assert sp.trace((w.T*transpose_G.T)**2)/transpose_I**2 == ratio
        scaled_I, scaled_G = epsilon_contraction(3*w, klein=True)
        assert scaled_I == 3**4*I and scaled_G == 3**3*G
        assert all(entry.q % prime for entry in w)
        reduced_I = boundary.point.residue(I, prime)
        assert reduced_I
        residue = boundary.point.residue(ratio, prime)
        ratios.append(ratio)
        residues.append(residue)
        records.append({'parameter': str(value), 'I4': str(I),
                        'trace_C_squared': str(trace_square), 'J': str(ratio),
                        'I4_mod_1009': reduced_I, 'J_mod_1009': residue,
                        'dual_line_check': line})
        if first_tensor is None:
            first_tensor = w
        print(f'{value}: I4 mod {prime}={reduced_I}, J mod {prime}={residue}', flush=True)
    assert len(set(ratios)) == 4 and len(set(residues)) == 4
    assert residues == [544, 435, 880, 332]
    covariance = covariance_check(first_tensor)
    certificate = {'invariant': 'tr((W*gradient(I4)^T)^2)/I4^2',
                   'normalization': 'four alternating volume contractions divided by 4!',
                   'prime': prime, 'fibers': records,
                   'nonmonomial_covariance_check': covariance,
                   'scope': 'Exact projective GL4^4 and shift-two invariant values. '
                       'Together with the independently certified degree-seven defect positions, '
                       'these distinguish all four fibers under indexed isomorphism and every index shift. '
                       'No assertion about ungraded algebra isomorphisms or derived equivalence is made.'}
    canonical = json.dumps(certificate, sort_keys=True, separators=(',', ':'))
    digest = hashlib.sha256(canonical.encode()).hexdigest()
    if args.certificate_json:
        args.certificate_json.parent.mkdir(parents=True, exist_ok=True)
        args.certificate_json.write_text(json.dumps(certificate, indent=2, sort_keys=True)+'\n')
    print(json.dumps({'status': 'PASS', 'seconds': round(perf_counter()-started, 3),
                      'parameters': [str(t) for t in PARAMETERS], 'J_mod_1009': residues,
                      'certificate_sha256': digest}, indent=2))


if __name__ == '__main__':
    main()
