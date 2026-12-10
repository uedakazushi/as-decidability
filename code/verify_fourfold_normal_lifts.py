#!/usr/bin/env python3
"""Exact certificates for normal lifts of the fourfold-line section algebra.

The four-parameter naive lift has the six commutator relations, including
zw = wz - delta_i xy, and does not impose x^2 = y^2 = 0. Universal cubic
overlaps detect its standard-AS locus. A separate elimination recognizes
the shift-two locus of the quotient, not the existence of every normal lift.
All arithmetic is exact over QQ or the displayed polynomial rings.

as-decidability, 2026-12-11 / v0.26.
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
            'scope': 'Necessity for arbitrary shift-two isomorphisms uses the paper curve/Picard reconstruction. Lift obstruction requires descent of a pencil-preserving normalizing automorphism.'}


def compute_certificate():
    return {'status': 'PASS', 'version': '0.26',
            'naive_lift': naive_lift_overlaps(),
            'constant_frobenius': constant_frobenius_certificate(),
            'quotient_shift_two': quotient_shift_two_locus()}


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
                      'quotient_shift_two_locus': '(d2,d3)=+(d0,d1) or -(d0,d1)'},
                     ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
