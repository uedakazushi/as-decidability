#!/usr/bin/env python3
"""Exact certificates for normal lifts of the fourfold-line section algebra.

The four-parameter naive lift has the six commutator relations, including
zw = wz - delta_i xy, and does not impose x^2 = y^2 = 0. Universal cubic
overlaps detect its standard-AS locus. A separate elimination recognizes
the shift-two locus of the quotient, not the existence of every normal lift.
Universal cubic certificates prove stationarity throughout the Grassmann
chart transverse to the two fixed square relations. The paper supplies
the filtration and finite-period argument; nontransverse lifts are separate.
All arithmetic is exact over QQ or the displayed polynomial rings.

as-decidability, 2026-12-11 / v0.27.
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

from verify_balanced_curve_certificates import (
    fourfold_relations, quadratic_tensor_dimensions,
)


def reduction_engine(parameters, dual=False):
    """Normal forms use w<z<x<y; the dual uses exterior square relations."""
    def reducible(pair):
        return pair[0] > pair[1] or (dual and pair[0] == pair[1])

    def one_step(word, position):
        left, right = word[position:position+2]
        assert reducible((left, right))
        if dual and left == right:
            return {}
        swapped = word[:position]+(right, left)+word[position+2:]
        result = {swapped: sp.Integer(-1 if dual else 1)}
        parameter = parameters[position % len(parameters)]
        if not dual and (left, right) == (1, 0):
            result[word[:position]+(2, 3)+word[position+2:]] = -parameter
        if dual and (left, right) == (3, 2):
            result[word[:position]+(0, 1)+word[position+2:]] = -parameter
        return result

    @lru_cache(None)
    def normal_form(word):
        for position in range(len(word)-1):
            if reducible(word[position:position+2]):
                return tuple(sorted(expand(one_step(word, position)).items()))
        return ((word, sp.Integer(1)),)

    def expand(polynomial):
        result = defaultdict(lambda: sp.Integer(0))
        for word, coefficient in polynomial.items():
            for reduced, scalar in normal_form(word):
                result[reduced] += coefficient*scalar
        return {word: sp.expand(c) for word, c in result.items()
                if sp.expand(c) != 0}

    def overlaps():
        result = {}
        for word in product(range(4), repeat=3):
            if reducible(word[:2]) and reducible(word[1:]):
                left, right = expand(one_step(word, 0)), expand(one_step(word, 1))
                residual = {w: sp.expand(left.get(w, 0)-right.get(w, 0))
                            for w in set(left)|set(right)}
                result[word] = {w: c for w, c in residual.items() if c != 0}
        return result

    return normal_form, overlaps


def serialize_polynomial(polynomial):
    return {''.join('wzxy'[i] for i in word): str(coefficient)
            for word, coefficient in sorted(polynomial.items())}


def naive_lift_overlaps():
    a, b = sp.symbols('a b')
    _, overlaps = reduction_engine((a, b))
    result = overlaps()
    assert len(result) == 4
    assert result[(2, 1, 0)] == {(2, 2, 3): b-a}
    assert result[(3, 1, 0)] == {(2, 3, 3): b-a}
    assert not result[(3, 2, 0)] and not result[(3, 2, 1)]
    dimensions = []
    for parameters, expected in [((0, 0), (20, 4)), ((0, 1), (18, 2)),
                                 ((2, -3), (18, 2))]:
        relations = [fourfold_relations(t)[:6, :] for t in parameters]
        dual = [sp.Matrix.hstack(*r.nullspace()).T for r in relations]
        primal_certificate = quadratic_tensor_dimensions(relations, 3)
        dual_certificate = quadratic_tensor_dimensions(dual, 3)
        assert primal_certificate['dimensions'][3] == expected[0]
        assert dual_certificate['dimensions'][3] == expected[1]
        dimensions.append({'adjacent_parameters': list(parameters),
                           'primal': primal_certificate, 'dual': dual_certificate})
    d = sp.symbols('d0:4')
    ideal = sp.groebner([d[(i+1) % 4]-d[i] for i in range(4)], *d)
    assert list(ideal) == [d[0]-d[3], d[1]-d[3], d[2]-d[3]]
    return {'coefficient_ring': 'QQ[a,b]',
            'cubic_overlaps': {''.join('wzxy'[i] for i in word):
                              serialize_polynomial(polynomial)
                              for word, polynomial in sorted(result.items())},
            'degree_three_dimensions': dimensions,
            'four_periodic_standard_AS_locus_ideal': [str(f) for f in ideal],
            'scope': 'All-degree sufficiency uses the paper PBW/Frobenius proof; the equations are necessary already in degree three.'}


def constant_frobenius_certificate():
    d = sp.Symbol('d')
    _, primal_overlaps = reduction_engine((d,))
    assert all(not residual for residual in primal_overlaps().values())
    normal_form, dual_overlaps = reduction_engine((d,), dual=True)
    critical = dual_overlaps()
    assert len(critical) == 20
    assert all(not residual for residual in critical.values())
    # Verify that the displayed skew exterior relations annihilate exactly
    # the six primal quadratic relations.
    primal = fourfold_relations(d)[:6, :]
    dual_rows = []
    for i in range(4):
        row = [0]*16
        row[5*i] = 1
        dual_rows.append(row)
    for i, j in combinations(range(4), 2):
        row = [0]*16
        row[4*i+j] = row[4*j+i] = 1
        if (i, j) == (2, 3):
            row[1] = d
        dual_rows.append(row)
    dual = sp.Matrix(dual_rows)
    assert primal*dual.T == sp.zeros(6, 10)
    assert primal.rank() == 6 and dual.rank() == 10
    top = (0, 1, 2, 3)
    bases = [list(combinations(range(4), n)) for n in range(5)]
    pairings = []
    for n in range(5):
        matrix = sp.Matrix([
            [dict(normal_form(left+right)).get(top, 0)
             for right in bases[4-n]] for left in bases[n]])
        determinant = sp.expand(matrix.det())
        assert determinant in (1, -1)
        pairings.append({'degrees': [n, 4-n], 'matrix': [[str(c) for c in row]
                         for row in matrix.tolist()], 'determinant': int(determinant)})
    return {'coefficient_ring': 'QQ[d]', 'primal_cubic_overlaps': 4,
            'dual_cubic_overlaps': 20, 'all_residuals_zero': True,
            'dual_dimensions': [1, 4, 6, 4, 1, 0],
            'dual_relations_are_the_exact_annihilator': True,
            'top_pairings': pairings,
            'scope': 'Termination and all-degree PBW independence are paper proofs; these are universal finite identities.'}


def quotient_shift_two_locus():
    a, inv = sp.symbols('a inv')
    d = sp.symbols('d0:4')
    equations = [a*inv-1]+[d[(i+2) % 4]-a*d[i] for i in range(4)]
    elimination = sp.groebner(equations, a, inv, *d, order='lex')
    eliminated = [f for f in elimination if not f.has(a, inv)]
    expected = [(d[2]-d[0])*(d[2]+d[0]),
                (d[2]-d[0])*(d[3]+d[1]),
                (d[3]-d[1])*(d[2]+d[0]),
                (d[3]-d[1])*(d[3]+d[1])]
    actual_basis = sp.groebner(eliminated, *d)
    expected_basis = sp.groebner(expected, *d)
    assert list(actual_basis) == list(expected_basis)
    # Each polynomial is the product of a generator of each plane ideal.
    # This equals their intersection because the four linear generators
    # form coordinates in characteristic zero.
    coordinate_matrix = sp.Matrix([[sp.diff(f, x) for x in d]
                                  for f in [d[2]-d[0], d[3]-d[1],
                                            d[2]+d[0], d[3]+d[1]]])
    assert abs(coordinate_matrix.det()) == 4
    # Check the explicit arrow map x_i -> a x_{i+2}, with other letters fixed.
    for sign in (1, -1):
        u, v = sp.symbols('u v')
        parameters = (u, v, sign*u, sign*v)
        arrow = sp.diag(1, 1, sign, 1)
        tensor = sp.kronecker_product(arrow, arrow)
        for i in range(4):
            source = fourfold_relations(parameters[i])
            image = source*tensor
            target = fourfold_relations(parameters[(i+2) % 4])
            assert sp.Matrix.vstack(image, target).rank() == 8
        assert arrow*arrow == sp.eye(4)
    examples = []
    for point in [(1, 1, 1, 1), (1, 2, 1, 2), (1, 2, -1, -2), (1, 0, 2, 0)]:
        substitutions = dict(zip(d, point))
        in_union = all(f.subs(substitutions) == 0 for f in actual_basis)
        naive_as = len(set(point)) == 1
        examples.append({'parameters': list(point), 'quotient_shift_two': in_union,
                         'naive_standard_AS': naive_as})
    assert [x['quotient_shift_two'] for x in examples] == [True, True, True, False]
    return {'equations_before_elimination': [str(f) for f in equations],
            'eliminated_ideal': [str(f) for f in actual_basis],
            'planes': [['d2-d0', 'd3-d1'], ['d2+d0', 'd3+d1']],
            'intersection_ideal_checked': True,
            'explicit_shift_two_involutions_checked': True,
            'examples': examples,
            'scope': 'Necessity for arbitrary shift-two isomorphisms uses the paper curve/Picard reconstruction. The last stage of every sequential normal regular quadratic cut induces the shift-two isomorphism on the final quotient; no ambient pencil preservation is required.'}


def transverse_rigidity_certificate():
    """Universal finite identities used by the all-chart cubic rigidity proof."""
    a0, b0, a1, b1 = sp.symbols('a0 b0 a1 b1')
    r0 = sp.Matrix([[-a0, -1, 1, -b0]])
    r1 = sp.Matrix([[-a1, -1, 1, -b1]])
    adjacent = r0.col_join(r1)
    two_minors = [adjacent[:, list(c)].det() for c in combinations(range(4), 2)]
    assert list(sp.groebner(two_minors, a0, b0, a1, b1)) == [a0-a1, b0-b1]
    inserted = sp.Matrix.vstack(sp.kronecker_product(r0, sp.eye(2)),
                                sp.kronecker_product(sp.eye(2), r1))
    minors3 = [sp.expand(inserted[list(rows), list(cols)].det())
               for rows in combinations(range(4), 3)
               for cols in combinations(range(8), 3)]
    minors4 = [sp.expand(inserted[:, list(cols)].det())
               for cols in combinations(range(8), 4)]
    assert list(sp.groebner(minors3, a0, b0, a1, b1)) == [1]
    rank_three_locus = list(sp.groebner(minors4, a0, b0, a1, b1))
    assert rank_three_locus == [a0+a1, b0+b1, a1*b1+1]
    constant_minors = [p.subs({a1: a0, b1: b0}) for p in minors4]
    assert list(sp.groebner(constant_minors, a0, b0)) == [1]

    def add(*polynomials):
        result = defaultdict(lambda: sp.Integer(0))
        for polynomial in polynomials:
            for word, scalar in polynomial.items():
                result[word] += scalar
        return {word: sp.expand(c) for word, c in result.items() if sp.expand(c) != 0}

    def neg(polynomial):
        return {word: -c for word, c in polynomial.items()}

    def multiply(left, right):
        result = defaultdict(lambda: sp.Integer(0))
        for u, a in left.items():
            for v, b in right.items():
                result[u+v] += a*b
        return add(result)

    generators = [{(j,): sp.Integer(1)} for j in range(4)]
    w, z = generators[:2]
    corrections = {}
    for start, s, u in product(range(2), range(2), (2, 3)):
        c, d = sp.symbols(f'D{start}{s}{u}x D{start}{s}{u}y')
        corrections[start, s, u] = {(2, 2): c, (3, 3): d}
    d0, d1, e0, e1, f0, f1 = sp.symbols('d0 d1 e0 e1 f0 f1')
    curvature = [{(2, 2): e0, (2, 3): -d0, (3, 3): f0},
                 {(2, 2): e1, (2, 3): -d1, (3, 3): f1}]

    def mixed(start, u, s):
        return add(multiply(generators[u], generators[s]),
                   neg(multiply(generators[s], generators[u])),
                   neg(corrections[start, s, u]))

    zw = [add(multiply(z, w), neg(multiply(w, z)), neg(f)) for f in curvature]
    constant_substitution = {}
    for s, u in product(range(2), (2, 3)):
        for word in ((2, 2), (3, 3)):
            constant_substitution[corrections[1, s, u][word]] = corrections[0, s, u][word]

    @lru_cache(None)
    def move_wz_left(word):
        for j in range(len(word)-1):
            u, s = word[j:j+2]
            if u in (2, 3) and s in (0, 1):
                step = {word[:j]+(s, u)+word[j+2:]: sp.Integer(1)}
                for pair, c in corrections[0, s, u].items():
                    step[word[:j]+pair+word[j+2:]] = c
                return tuple(reduce_mixed(step).items())
        return ((word, sp.Integer(1)),)

    def reduce_mixed(polynomial):
        return add(*[{v: c*d for v, d in move_wz_left(word)}
                     for word, c in polynomial.items()])

    def derive(polynomial, s):
        result = []
        for word, c in polynomial.items():
            for j, u in enumerate(word):
                assert u in (2, 3)
                result.append({word[:j]+pair+word[j+1:]: c*d
                               for pair, d in corrections[0, s, u].items()})
        return add(*result)

    for u in (2, 3):
        g = generators[u]
        shuffle = add(multiply(curvature[0], g), neg(multiply(g, curvature[1])),
                      multiply(z, corrections[1, 0, u]),
                      neg(multiply(corrections[0, 0, u], z)),
                      multiply(corrections[0, 1, u], w),
                      neg(multiply(w, corrections[1, 1, u])))
        relation_combination = add(multiply(g, zw[1]), multiply(mixed(0, u, 0), z),
                                   multiply(w, mixed(1, u, 1)),
                                   neg(multiply(mixed(0, u, 1), w)),
                                   neg(multiply(z, mixed(1, u, 0))),
                                   neg(multiply(zw[0], g)))
        assert shuffle == relation_combination
        leading = defaultdict(lambda: sp.Integer(0))
        for word, c in shuffle.items():
            if sum(letter < 2 for letter in word) == 1:
                canonical = tuple(v for v in word if v < 2)+tuple(v for v in word if v >= 2)
                leading[canonical] += c
        expected = add(multiply(z, add(corrections[1, 0, u], neg(corrections[0, 0, u]))),
                       multiply(w, add(corrections[0, 1, u], neg(corrections[1, 1, u]))))
        assert add(leading) == expected
        constant_shuffle = {word: c.subs(constant_substitution) for word, c in shuffle.items()}
        commutator = add(derive(corrections[0, 0, u], 1),
                         neg(derive(corrections[0, 1, u], 0)))
        assert reduce_mixed(constant_shuffle) == add(multiply(curvature[0], g),
                                                    neg(multiply(g, curvature[1])),
                                                    neg(commutator))
    binary_relation = {(3, 2): 1, (2, 3): -1, (2, 2): -a0, (3, 3): -b0}
    for s in range(2):
        commutator = add(multiply(binary_relation, generators[s]),
                         neg(multiply(generators[s], binary_relation)))
        assert reduce_mixed(commutator) == derive(binary_relation, s)

    q, rho, invrho, invq = sp.symbols('q rho invrho invq')
    quantum = sp.Matrix([[1-rho, 0, 0], [0, q-rho, 0], [0, 0, q*q-rho], [0, 0, 0],
                         [0, 0, 0], [1-rho*q*q, 0, 0], [0, 1-rho*q, 0], [0, 0, 1-rho]])
    minors = [sp.expand(quantum[list(rows), :].det()) for rows in combinations(range(8), 3)]
    invertible_chart = [invrho*(rho-1)-1, invq*(q+1)-1]
    assert list(sp.groebner(minors+invertible_chart, invrho, invq, q, rho)) == [1]
    jordan = sp.Matrix([[1-rho, 1, 2], [0, 1-rho, 2], [0, 0, 1-rho]])
    assert sp.expand(jordan.det()-(1-rho)**3) == 0
    return {'coefficient_field': 'QQ',
            'adjacent_binary_relation_rank_one_ideal': ['a0-a1', 'b0-b1'],
            'binary_cubic_insertion_shape': list(inserted.shape),
            'binary_cubic_rank_at_least_three_universally': True,
            'binary_cubic_rank_three_locus': [str(p) for p in rank_three_locus],
            'constant_binary_cubic_rank_four_universally': True,
            'nonconstant_binary_upper_bound_by_weights_3_2_1_0': [4, 6, 4, 5],
            'constant_binary_dimensions_by_weights_3_2_1_0': [4, 6, 6, 4],
            'universal_free_tensor_shuffle_identities': 2,
            'universal_weight_one_correction_differences_checked': True,
            'universal_constant_correction_curvature_identities_checked': True,
            'binary_derivation_relation_identities_checked': True,
            'quantum_scalar_intertwiner_rank_three_on_rho_ne_1_q_ne_minus_1': True,
            'quantum_includes_q_zero_monomial_case': True,
            'jordan_scalar_intertwiner_determinant': str(sp.factor(jordan.det())),
            'scope': 'Universal finite identities. The paper proves the weight decomposition, GL2 classification, and finite-period Fourier argument. The theorem covers only relation spaces complementary to the fixed square subspace.'}


def nontransverse_example_certificate():
    relations = fourfold_relations(0)[:6, :]
    relations[5, :] = sp.zeros(1, 16)
    relations[5, 10], relations[5, 15] = 1, -1
    # The original six rows are zw,xw,yw,xz,yz,yx in the helper ordering.
    q0, q1 = sp.zeros(1, 16), sp.zeros(1, 16)
    q0[0, 10] = 1
    q1[0, 11], q1[0, 14] = 1, -1
    quotient = sp.Matrix.vstack(relations, q0, q1)
    assert quotient.rank() == 8
    assert sp.Matrix.vstack(quotient, fourfold_relations(0)).rank() == 8
    change = sp.diag(1, 1, 1, 1)
    change[2:4, 2:4] = sp.Matrix([[1, 1], [1, -1]])
    tensor = sp.kronecker_product(change, change)
    transformed = relations*tensor
    quantum = fourfold_relations(0)[:6, :]
    quantum[5, 11], quantum[5, 14] = 1, 1
    assert transformed.rank() == 6
    assert sp.Matrix.vstack(transformed, quantum).rank() == 6
    target0, target1 = sp.zeros(1, 16), sp.zeros(1, 16)
    target0[0, 10] = target0[0, 15] = 1
    target1[0, 11] = -4
    assert sp.Matrix.vstack(transformed, q0*tensor-target0, q1*tensor-target1).rank() == 6
    return {'quotient_is_S_zero': True, 'linear_change_to_quantum_plane_times_polynomial': True,
            'q0_in_new_coordinates': 'u^2+v^2', 'q1_in_new_coordinates': '-4*u*v',
            'fixed_square_subspace_intersects_relations': True,
            'scope': 'Exact relation-space identities. AS regularity and the normal regular sequence are proved by the paper PBW and free-module arguments.'}


def compute_certificate():
    return {'status': 'PASS', 'version': '0.27',
            'naive_lift': naive_lift_overlaps(),
            'constant_frobenius': constant_frobenius_certificate(),
            'quotient_shift_two': quotient_shift_two_locus(),
            'transverse_cubic_rigidity': transverse_rigidity_certificate(),
            'nontransverse_example': nontransverse_example_certificate()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--certificate-json', type=Path)
    args = parser.parse_args()
    start = perf_counter()
    certificate = compute_certificate()
    payload = json.dumps(certificate, ensure_ascii=False, sort_keys=True,
                         separators=(',', ':')).encode()
    if args.certificate_json:
        args.certificate_json.parent.mkdir(parents=True, exist_ok=True)
        args.certificate_json.write_text(json.dumps(certificate, ensure_ascii=False,
                                                    indent=2)+'\n')
    print(json.dumps({'status': 'PASS', 'seconds': round(perf_counter()-start, 3),
                      'certificate_sha256': hashlib.sha256(payload).hexdigest(),
                      'naive_AS_locus': 'd0=d1=d2=d3',
                      'transverse_AS_lift_existence_locus': 'd0=d1=d2=d3',
                      'quotient_shift_two_locus': '(d2,d3)=+(d0,d1) or -(d0,d1)'},
                     ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
