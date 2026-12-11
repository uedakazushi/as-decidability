#!/usr/bin/env python3
"""Exact binary rigidity and nontransverse alternating-AS certificates.

The obstruction assumes one binary relation, cubic dimension 20, and
vanishing of the fifth quadratic-dual component at every starting vertex.
No periodic presentation or domain hypothesis is used in that theorem.
The positive family has a two-periodic presentation and constant quotient
parameter. All scalar parameters below are indeterminates over QQ.

as-decidability, 2026-12-11 / v0.28.
"""

import argparse
from collections import defaultdict
from functools import lru_cache
import hashlib
from itertools import combinations, product
import json
from pathlib import Path
from time import perf_counter

import sympy as sp

from verify_balanced_curve_certificates import fourfold_relations


def clean(polynomial):
    return {word: sp.expand(c) for word, c in polynomial.items()
            if sp.expand(c) != 0}


def add(*polynomials):
    result = defaultdict(lambda: sp.Integer(0))
    for polynomial in polynomials:
        for word, coefficient in polynomial.items():
            result[word] += coefficient
    return clean(result)


def scale(polynomial, scalar):
    return clean({word: scalar*c for word, c in polynomial.items()})


def concatenate(left, right):
    result = defaultdict(lambda: sp.Integer(0))
    for u, a in left.items():
        for v, b in right.items():
            result[u+v] += a*b
    return clean(result)


def binary_insertion_certificate():
    a0, b0, g0, a1, b1, g1 = sp.symbols('a0 b0 g0 a1 b1 g1')
    variables = (a0, b0, g0, a1, b1, g1)
    r0, r1 = sp.Matrix([[a0, g0, -g0, b0]]), sp.Matrix([[a1, g1, -g1, b1]])
    inserted = sp.Matrix.vstack(sp.kronecker_product(r0, sp.eye(2)),
                                sp.kronecker_product(sp.eye(2), r1))
    minors3 = [sp.expand(inserted[list(rows), list(cols)].det())
               for rows in combinations(range(4), 3)
               for cols in combinations(range(8), 3)]
    charts = []
    for left, right in product((a0, b0, g0), (a1, b1, g1)):
        substitution = {left: 1, right: 1}
        remaining = [v for v in variables if v not in substitution]
        ideal = sp.groebner([p.subs(substitution) for p in minors3], *remaining)
        assert list(ideal) == [1]
        charts.append([str(left), str(right)])
    minors4 = [sp.expand(inserted[:, list(cols)].det())
               for cols in combinations(range(8), 4)]
    constant = [p.subs({a1: a0, b1: b0, g1: g0}) for p in minors4]
    assert list(sp.groebner([p.subs(g0, 1) for p in constant], a0, b0)) == [1]
    inverse = sp.Symbol('inverse_ab')
    symmetric = [p.subs(g0, 0) for p in constant]
    assert list(sp.groebner(symmetric+[inverse*a0*b0-1], inverse, a0, b0)) == [1]
    for square in ({a0: 1, b0: 0, g0: 0}, {a0: 0, b0: 1, g0: 0}):
        fixed = inserted.subs({a1: a0, b1: b0, g1: g0}).subs(square)
        assert fixed.rank() == 3
    a, g, t = sp.symbols('a g t', nonzero=True)
    change = sp.Matrix([[sp.Rational(1, 2), sp.Rational(1, 2)],
                        [1/(2*t), -1/(2*t)]])
    tensor = sp.kronecker_product(change, change)
    transformed = sp.Matrix([[a, g, -g, -a*t*t]])*tensor
    expected = sp.Matrix([[0, a/2-g/(2*t), a/2+g/(2*t), 0]])
    assert (transformed-expected).applyfunc(sp.simplify) == sp.zeros(1, 4)
    commutator = sp.Matrix([[0, 1, -1, 0]])*tensor
    assert commutator == sp.Matrix([[0, -1/(2*t), 1/(2*t), 0]])
    # A pure square at every position supplies the same nonzero fivefold
    # tensor in all four positioned relation spaces, independently of
    # any other ambient relation.
    for letter in (0, 1):
        unit = sp.zeros(1, 2)
        unit[letter] = 1
        power = lambda n: sp.kronecker_product(*([unit]*n)) if n else sp.ones(1, 1)
        fivefold = power(5)
        assert sum(fivefold) == 1
        for position in range(4):
            assert sp.kronecker_product(power(position), power(2),
                                        power(3-position)) == fivefold
    return {'binary_cubic_insertion_shape': list(inserted.shape),
            'rank_at_least_three_on_all_nine_projective_charts': charts,
            'constant_nonsquare_binary_rank_four': True,
            'constant_square_binary_rank_three': True,
            'binary_GL2_normal_form_identity': True,
            'antisymmetric_direction_becomes_uv_in_q_minus_one_case': True,
            'pure_square_fivefold_tensor_checked_at_all_four_positions': True}


def intertwiner_and_curvature_certificate():
    q, rho, ir, iq = sp.symbols('q rho inverse_rho inverse_q')
    scalar = sp.Matrix([[1-rho, 0, 0], [0, q-rho, 0], [0, 0, q*q-rho],
                        [0, 0, 0], [0, 0, 0], [1-rho*q*q, 0, 0],
                        [0, 1-rho*q, 0], [0, 0, 1-rho]])
    minors = [sp.expand(scalar[list(rows), :].det())
              for rows in combinations(range(8), 3)]
    assert list(sp.groebner(minors+[ir*(rho-1)-1, iq*(q+1)-1],
                            ir, iq, q, rho)) == [1]
    exceptional = scalar.subs({q: -1, rho: -1})
    assert exceptional.rank() == 2
    assert exceptional.nullspace() == [sp.Matrix([0, 1, 0])]
    symmetric_minors = [p.subs(q, -1) for p in minors]
    assert list(sp.groebner(symmetric_minors+[ir*(rho-1)-1, iq*(rho+1)-1],
                            ir, iq, rho)) == [1]
    # Columns are A_i,B_i,C_i,A_{i+1},B_{i+1},C_{i+1}.
    quantum_sequence = sp.Matrix([
        [1, 0, 0, -1, 0, 0], [0, q, 0, 0, -1, 0],
        [0, 0, q*q, 0, 0, -1], [1, 0, 0, -q*q, 0, 0],
        [0, 1, 0, 0, -q, 0], [0, 0, 1, 0, 0, -1]])
    quantum_det = sp.factor(quantum_sequence.det())
    assert sp.expand(quantum_det**2-(q*q-1)**6) == 0
    for sign in (1, -1):
        matrix = quantum_sequence.subs(q, sign)
        basis = sp.Matrix([[1, 0, 0], [0, 1, 0], [0, 0, 1],
                           [1, 0, 0], [0, sign, 0], [0, 0, 1]])
        assert matrix.rank() == 3 and matrix*basis == sp.zeros(6, 3)
    jordan_sequence = sp.Matrix([
        [1, 1, 2, -1, 0, 0], [0, 1, 2, 0, -1, 0],
        [0, 0, 1, 0, 0, -1], [0, 0, 0, 2, 0, 0],
        [1, 0, 0, -1, -1, 0], [0, 1, 0, 0, -1, 0]])
    jordan_det = jordan_sequence.det()
    assert jordan_det != 0

    x, y = sp.symbols('x y')
    az, bz, cz, dz, aw, bw, cw, dw = sp.symbols('az bz cz dz aw bw cw dw')
    dzx, dzy = az*x*x+bz*y*y, cz*x*x+dz*y*y
    dwx, dwy = aw*x*x+bw*y*y, cw*x*x+dw*y*y
    derive_z = lambda f: sp.diff(f, x)*dzx+sp.diff(f, y)*dzy
    derive_w = lambda f: sp.diff(f, x)*dwx+sp.diff(f, y)*dwy
    kx = sp.Poly(sp.expand(derive_z(dwx)-derive_w(dzx)), x, y)
    ky = sp.Poly(sp.expand(derive_z(dwy)-derive_w(dzy)), x, y)
    assert kx.coeff_monomial(x**3) == ky.coeff_monomial(y**3) == 0
    assert sp.expand(kx.coeff_monomial(x*x*y)+ky.coeff_monomial(x*y*y)) == 0

    def qminus_normal(polynomial):
        result = defaultdict(lambda: sp.Integer(0))
        for word, coefficient in polynomial.items():
            inversions = sum(word[i] > word[j] for i in range(len(word))
                             for j in range(i+1, len(word)))
            result[tuple(sorted(word))] += (-1)**inversions*coefficient
        return clean(result)

    def derivative(polynomial, du, dv):
        result = []
        for word, coefficient in polynomial.items():
            for position, letter in enumerate(word):
                values = du if letter == 0 else dv
                result.append({word[:position]+pair+word[position+1:]: coefficient*c
                               for pair, c in values.items()})
        return qminus_normal(add(*result))

    a, b, c, d = sp.symbols('a b c d')
    du = {(0, 0): a, (1, 1): a, (0, 1): b}
    dv = {(0, 0): c, (1, 1): c, (0, 1): d}
    derivative_relation = derivative({(0, 1): 1, (1, 0): 1}, du, dv)
    assert derivative_relation == {(0, 0, 1): 2*a, (1, 1, 1): 2*a,
                                    (0, 0, 0): 2*c, (0, 1, 1): 2*c}
    b_z, d_z, b_w, d_w = sp.symbols('b_z d_z b_w d_w')
    zu, zv = {(0, 1): b_z}, {(0, 1): d_z}
    wu, wv = {(0, 1): b_w}, {(0, 1): d_w}
    ku = add(derivative(wu, zu, zv), scale(derivative(zu, wu, wv), -1))
    kv = add(derivative(wv, zu, zv), scale(derivative(zv, wu, wv), -1))
    k = b_w*d_z-b_z*d_w
    assert ku == {(0, 0, 1): sp.expand(k)}
    assert kv == {(0, 1, 1): sp.expand(-k)}
    a0, b0, c0, a1, b1, c1 = sp.symbols('A0 B0 C0 A1 B1 C1')
    f0, f1 = {(0, 0): a0, (0, 1): b0, (1, 1): c0}, {
        (0, 0): a1, (0, 1): b1, (1, 1): c1}
    for letter, target in ((0, ku), (1, kv)):
        generator = {(letter,): 1}
        residual = qminus_normal(add(concatenate(f0, generator),
                                    scale(concatenate(generator, f1), -1),
                                    scale(target, -1)))
        substitution = {a1: a0, c1: c0, b1: -k-b0}
        assert not clean({word: v.subs(substitution) for word, v in residual.items()})
    return {'scalar_intertwiner_only_exception': 'q=rho=-1, span(uv)',
            'quantum_arbitrary_sequence_determinant': str(quantum_det),
            'jordan_arbitrary_sequence_determinant': int(jordan_det),
            'quantum_q_plus_minus_one_sequence_kernels_checked': True,
            'commutative_curvature_three_coefficient_identities': True,
            'anticommutative_derivation_preservation_identity': True,
            'anticommutative_curvature': {'K(u)': str(k)+'*u^2*v',
                                         'K(v)': str(-k)+'*u*v^2'},
            'anticommutative_curvature_recurrence': ['A1=A0', 'C1=C0', 'B1=-k-B0'],
            'periodicity_assumptions_used': False}


D, C = sp.symbols('d c')
LETTERS = 'wzuv'


class AlternatingNormalForms:
    def __init__(self, start=0, dual=False):
        self.start, self.dual = start % 2, dual

    def reducible(self, pair):
        return pair[0] > pair[1] or (self.dual and pair[0] == pair[1])

    def step(self, word, position):
        left, right = word[position:position+2]
        prefix, suffix = word[:position], word[position+2:]
        assert self.reducible((left, right))
        sign = (-1)**(self.start+position)
        if self.dual and left == right:
            if left < 2:
                return {}
            return {prefix+(0, 1)+suffix: -D if left == 2 else D}
        scalar = (1 if (left, right) == (3, 2) else -1) if self.dual else (
            -1 if (left, right) == (3, 2) else 1)
        result = {prefix+(right, left)+suffix: sp.Integer(scalar)}
        if self.dual and (left, right) == (3, 2):
            result[prefix+(0, 1)+suffix] = 4*sign*C
        if not self.dual and (left, right) == (1, 0):
            result[prefix+(2, 2)+suffix] = -D
            result[prefix+(3, 3)+suffix] = D
            result[prefix+(2, 3)+suffix] = -4*sign*C
        return clean(result)

    @lru_cache(None)
    def word(self, word):
        for position in range(len(word)-1):
            if self.reducible(word[position:position+2]):
                return tuple(self.reduce(self.step(word, position)).items())
        return ((word, sp.Integer(1)),)

    def reduce(self, polynomial):
        return add(*[{v: c*d for v, d in self.word(word)}
                     for word, c in polynomial.items()])

    def relations(self):
        return [add({pair: 1}, scale(self.step(pair, 0), -1))
                for pair in product(range(4), repeat=2) if self.reducible(pair)]

    def overlaps(self):
        checked = []
        for word in product(range(4), repeat=3):
            if self.reducible(word[:2]) and self.reducible(word[1:]):
                assert self.reduce(self.step(word, 0)) == self.reduce(self.step(word, 1))
                checked.append(''.join(LETTERS[i] for i in word))
        return checked


def relation_matrix(relations):
    return sp.Matrix([[r.get(pair, 0) for pair in product(range(4), repeat=2)]
                      for r in relations])


def alternating_as_certificate():
    records = []
    for start in (0, 1):
        ambient, dual = AlternatingNormalForms(start), AlternatingNormalForms(start, True)
        ar, er = relation_matrix(ambient.relations()), relation_matrix(dual.relations())
        assert ar.shape == (6, 16) and er.shape == (10, 16)
        assert ar*er.T == sp.zeros(6, 10)
        assert ar.rank() == 6 and er.rank() == 10
        primal_overlaps, dual_overlaps = ambient.overlaps(), dual.overlaps()
        assert len(primal_overlaps) == 4 and len(dual_overlaps) == 20
        pairings = []
        for degree in range(5):
            left = list(combinations(range(4), degree))
            right = list(combinations(range(4), 4-degree))
            matrix = sp.Matrix([[dict(dual.word(u+v)).get((0, 1, 2, 3), 0)
                                 for v in right] for u in left])
            determinant = sp.expand(matrix.det())
            assert determinant in (1, -1)
            pairings.append({'left_degree': degree, 'matrix': [[str(x) for x in row]
                             for row in matrix.tolist()], 'determinant': int(determinant)})
        q0, q1 = {(2, 2): 1, (3, 3): 1}, {(2, 3): -4}
        for letter in range(4):
            generator = {(letter,): 1}
            assert ambient.reduce(concatenate(generator, q0)) == ambient.reduce(
                concatenate(q0, generator))
            sign = -1 if letter >= 2 else 1
            assert ambient.reduce(concatenate(generator, q1)) == ambient.reduce(
                concatenate(q1, scale(generator, sign)))
        automorphism = sp.diag(1, 1, -1, -1)
        assert sp.Matrix.vstack(ar, ar*sp.kronecker_product(automorphism, automorphism)).rank() == 6
        original = sp.zeros(6, 16)
        original[0, 10], original[0, 15] = 1, -1
        for row, (u, s) in enumerate(((2, 0), (3, 0), (2, 1), (3, 1)), 1):
            original[row, 4*u+s], original[row, 4*s+u] = 1, -1
        original[5, 4], original[5, 1] = 1, -1
        original[5, 11] = D/2-(-1)**start*C
        original[5, 14] = D/2+(-1)**start*C
        assert original[:, [10, 8, 12, 9, 13, 4]].det() in (1, -1)
        change = sp.diag(1, 1, 1, 1)
        change[2:4, 2:4] = sp.Matrix([[1, 1], [1, -1]])
        assert sp.Matrix.vstack(ar, original*sp.kronecker_product(change, change)).rank() == 6
        old_q0, old_q1 = sp.zeros(1, 16), sp.zeros(1, 16)
        old_q0[0, 10] = 1
        old_q1[0, 11], old_q1[0, 14] = 1, -1
        quotient = sp.Matrix.vstack(original, old_q0, old_q1)
        assert quotient[:, [10, 15, 8, 12, 9, 13, 4, 14]].det() in (1, -1)
        assert sp.Matrix.vstack(quotient, fourfold_relations(D)).rank() == 8
        # The relation line is one-dimensional and lies in the fixed
        # square subspace, so this is outside the previous transverse chart.
        outside_binary = [j for j in range(16) if j not in (10, 11, 14, 15)]
        assert original[:, outside_binary].rank() == 5
        records.append({'start_parity': start, 'ambient_critical_words': primal_overlaps,
                        'dual_critical_words': dual_overlaps,
                        'dual_pairings': pairings,
                        'exact_dual_relation_orthogonality': True,
                        'q0_and_q1_normalizing_identities': True,
                        'quotient_relation_space_is_S_d': True,
                        'binary_relation_dimension': 1, 'transverse_to_fixed_squares': False})
    return {'coefficient_ring': 'QQ[d,c]', 'parities': records,
            'dual_dimensions_from_PBW': [1, 4, 6, 4, 1, 0],
            'scope': 'Universal finite identities and all critical overlaps. Termination, the all-degree PBW/Koszul argument, and regularity of the normal sequence are proved in the paper. A nonconstant presentation is not asserted to have minimal indexed period two.'}


def compute_certificate():
    return {'version': '0.28', 'status': 'PASS',
            'binary_insertions': binary_insertion_certificate(),
            'intertwiners_and_curvature': intertwiner_and_curvature_certificate(),
            'alternating_nontransverse_AS_family': alternating_as_certificate(),
            'scope': 'The rank-five obstruction uses no periodicity and no domain hypothesis. No pure-tensor exclusion for arbitrary AS algebras is asserted by this script.'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--certificate-json', type=Path)
    args = parser.parse_args()
    started = perf_counter()
    certificate = compute_certificate()
    payload = json.dumps(certificate, ensure_ascii=False, sort_keys=True,
                         separators=(',', ':')).encode()
    if args.certificate_json:
        args.certificate_json.parent.mkdir(parents=True, exist_ok=True)
        args.certificate_json.write_text(json.dumps(certificate, ensure_ascii=False,
                                                    indent=2)+'\n')
    print(json.dumps({'status': 'PASS', 'seconds': round(perf_counter()-started, 3),
                      'certificate_sha256': hashlib.sha256(payload).hexdigest(),
                      'rank_five_quotient_parameters': 'delta_i is constant, without periodicity assumptions',
                      'symmetric_curvature_variation': 'alternating commutator direction only'},
                     ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
