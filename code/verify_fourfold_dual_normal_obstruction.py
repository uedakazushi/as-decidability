#!/usr/bin/env python3
"""Exact finite checks for the fourfold-line dual projection obstruction.

The paper proves the all-index normal-family and socle-propagation lemmas.
This script checks quadratic annihilators over QQ[delta], the parity gauge
to a commutative binary plane, finite multiplication ranks including a
double-root quadric, and the restriction-rank formula in every stratum.
It does not infer all-degree regularity from the finite matrix checks.

as-decidability, 2026-12-11 / v0.28.
"""

import argparse
from collections import defaultdict
import hashlib
from itertools import product
import json
from pathlib import Path
from time import perf_counter

import sympy as sp


DELTA = sp.Symbol('delta')
WORDS2 = tuple(product(range(4), repeat=2))


def relation_matrix(relations):
    return sp.Matrix([[relation.get(word, 0) for word in WORDS2]
                      for relation in relations])


def relation_spaces():
    # Letter order x,y,w,z.  The first three rows span the pure binary T.
    primal = [{(0, 0): 1}, {(1, 1): 1}, {(1, 0): 1, (0, 1): -1}]
    primal.extend({(u, v): 1, (v, u): -1}
                  for u, v in ((0, 2), (1, 2), (0, 3), (1, 3)))
    primal.append({(3, 2): 1, (2, 3): -1, (0, 1): DELTA})
    dual = [{(2, 2): 1}, {(3, 3): 1}]
    dual.extend({(u, v): 1, (v, u): 1}
                for u, v in ((2, 0), (2, 1), (3, 0), (3, 1), (3, 2)))
    dual.append({(1, 0): 1, (0, 1): 1, (2, 3): DELTA})
    return relation_matrix(primal), relation_matrix(dual)


def anticommuting_product(left, right):
    """PBW monomials are (X exponent, Y exponent)."""
    result = defaultdict(lambda: sp.Integer(0))
    for (a, b), scalar in left.items():
        for (c, d), other in right.items():
            result[(a+c, b+d)] += scalar*other*(-1)**(b*c)
    return {word: sp.expand(value) for word, value in result.items()
            if sp.expand(value) != 0}


def difference(left, right):
    return {word: sp.expand(left.get(word, 0)-right.get(word, 0))
            for word in set(left)|set(right)
            if sp.expand(left.get(word, 0)-right.get(word, 0)) != 0}


def binary_basis(degree):
    return [(degree-j, j) for j in range(degree+1)]


def polynomial_coordinates(polynomial, degree):
    assert set(polynomial).issubset(binary_basis(degree))
    return sp.Matrix([polynomial.get(word, 0) for word in binary_basis(degree)])


def indexed_quadric(coefficients, index):
    # Inverse of X_i -> s, Y_i -> (-1)^i t on a common commutative quadric.
    a, b, c = coefficients
    return {word: value for word, value in
            { (2, 0): a, (1, 1): (-1)**(index+1)*b, (0, 2): -c }.items()
            if value != 0}


def multiplication_matrix(quadric, degree, right=False):
    columns = []
    for word in binary_basis(degree):
        value = (anticommuting_product({word: 1}, quadric) if right
                 else anticommuting_product(quadric, {word: 1}))
        columns.append(polynomial_coordinates(value, degree+2))
    return sp.Matrix.hstack(*columns)


def commutative_relation_columns(coefficients, degree):
    if degree < 2:
        return sp.zeros(degree+1, 0)
    matrix = sp.zeros(degree+1, degree-1)
    for j in range(degree-1):
        for k, value in enumerate(coefficients):
            matrix[j+k, j] = value
    return matrix


def commutative_linear_matrix(coefficients, degree):
    a, b = coefficients
    matrix = sp.zeros(degree+2, degree+1)
    for j in range(degree+1):
        matrix[j, j] = a
        matrix[j+1, j] = b
    return matrix


def normal_family_checks():
    a, b, c, s, t = sp.symbols('a b c s t')
    generators = [{(1, 0): 1}, {(0, 1): 1}]
    universal = []
    for index in (0, 1):
        current = indexed_quadric((a, b, c), index)
        following = indexed_quadric((a, b, c), index+1)
        for generator in generators:
            assert anticommuting_product(current, generator) == anticommuting_product(generator, following)
        # Direct parity-gauge image of the three quadratic PBW monomials.
        image = sum(coefficient*s**x*t**y*(-1)**sum(range(index+x, index+x+y))
                    for (x, y), coefficient in current.items())
        assert sp.expand(image-(a*s*s+b*s*t+c*t*t)) == 0
        universal.append({'index_parity': index,
                          'quadric_coefficients_X2_XY_Y2': [str(current.get(word, 0))
                                                           for word in binary_basis(2)]})

    models = []
    examples = [('double_root', (1, 0, 0), (0, 1)),
                ('two_distinct_lines', (0, 1, 0), (1, 1)),
                ('rational_irreducible', (1, 0, 1), (1, 0)),
                ('mixed_quadric', (1, 1, 1), (1, 0))]
    for name, coefficients, linear in examples:
        quadric = sum(value*s**(2-j)*t**j for j, value in enumerate(coefficients))
        ell = linear[0]*s+linear[1]*t
        assert sp.gcd(quadric, ell) == 1
        ranks = []
        quotient_dimensions = []
        for degree in range(7):
            for index in (0, 1):
                left = multiplication_matrix(indexed_quadric(coefficients, index), degree)
                right = multiplication_matrix(indexed_quadric(coefficients, index+degree), degree, right=True)
                assert left.rank() == right.rank() == degree+1
                assert sp.Matrix.hstack(left, right).rank() == degree+1
            relations = commutative_relation_columns(coefficients, degree)
            h = degree+1-relations.rank()
            assert h == (1 if degree == 0 else 2)
            target_relations = commutative_relation_columns(coefficients, degree+1)
            multiplication = commutative_linear_matrix(linear, degree)
            image_rank = sp.Matrix.hstack(target_relations, multiplication).rank()-target_relations.rank()
            assert image_rank == h
            quotient_dimensions.append(h)
            ranks.append({'source_degree': degree, 'quadric_left_and_right_rank': degree+1,
                          'regular_linear_rank_on_quotient': image_rank})
        models.append({'name': name, 'commutative_quadric': str(quadric),
                       'regular_linear_element': str(ell),
                       'quotient_dimensions_through_six': quotient_dimensions,
                       'ranks': ranks})
    return {'universal_parity_gauge_normal_families': universal, 'models': models}


def restriction_rank_checks(primal):
    pure = sp.eye(8)[:3, :]
    records = []
    for intersection in (1, 2, 3):
        rows = [list(sp.eye(8).row(j)) for j in range(intersection)]
        for j in range(6-intersection):
            row = list(sp.eye(8).row(3+j))
            row[(j+1) % 3] += j+1
            rows.append(row)
        coefficients = sp.Matrix(rows)
        assert coefficients.rank() == 6
        actual_intersection = 6+3-sp.Matrix.vstack(coefficients, pure).rank()
        assert actual_intersection == intersection
        kernel = sp.Matrix.hstack(*coefficients.nullspace())
        restricted = kernel[:3, :]
        assert restricted.rank() == 3-intersection
        tensor_checks = []
        for parameter in (0, 1, -2):
            q = primal.subs(DELTA, parameter)
            r = coefficients*q
            annihilator = sp.Matrix.hstack(*r.nullspace())
            assert annihilator.cols == 10
            projected_rank = (q[:3, :]*annihilator).rank()
            assert projected_rank == 3-intersection
            tensor_checks.append({'delta': parameter, 'tensor_restriction_rank': projected_rank})
        records.append({'dimension_R_intersect_T': intersection,
                        'restriction_rank_on_two_dimensional_kernel': restricted.rank(),
                        'full_tensor_checks': tensor_checks})
    return records


def nonnormal_single_cut():
    h = {(2, 0): 1, (1, 1): 1, (0, 2): 1}
    x, y = {(1, 0): 1}, {(0, 1): 1}
    assert difference(anticommuting_product(h, x), anticommuting_product(x, h)) == {(2, 1): -2}
    assert difference(anticommuting_product(h, y), anticommuting_product(y, h)) == {(1, 2): 2}
    left, right = multiplication_matrix(h, 1), multiplication_matrix(h, 1, right=True)
    assert left.rank() == right.rank() == 2
    assert sp.Matrix.hstack(left, right).rank() == 4
    return {'quadric': 'X^2+X*Y+Y^2', 'left_and_right_cubic_image_rank': 2,
            'joint_cubic_image_rank': 4, 'quotient_dimensions': [1, 2, 2, 0],
            'scope': 'The cubic component vanishes, hence all higher components vanish. This nonnormal single cut illustrates why normality cannot be omitted.'}


def compute_certificate():
    primal, dual = relation_spaces()
    assert primal*dual.T == sp.zeros(8, 8)
    primal_pivots = [0, 5, 4, 2, 6, 3, 7, 14]
    dual_pivots = [10, 15, 8, 9, 12, 13, 14, 4]
    assert primal[:, primal_pivots].det() == 1
    assert dual[:, dual_pivots].det() == 1
    binary_columns = [0, 1, 4, 5]
    projection = dual[:, binary_columns]
    assert projection.rank() == 1
    assert list(projection[-1, :]) == [0, 1, 1, 0]
    return {'version': '0.28', 'coefficient_ring': 'QQ[delta]',
            'primal_and_dual_relation_ranks': [8, 8],
            'quadratic_annihilator_pairing_zero': True,
            'binary_projection_relation': 'X_i*Y_(i+1)+Y_i*X_(i+1)',
            'normal_family_and_socle_models': normal_family_checks(),
            'relation_restriction_rank_strata': restriction_rank_checks(primal),
            'nonnormal_single_cut_counterexample': nonnormal_single_cut(),
            'scope': 'Finite exact symbolic and QQ checks. The all-index propagation, all-degree regularity and exclusion of rank-two/rank-three pure relation strata are mathematical proofs in fourfold-dual-normal-obstruction.tex. No domain hypothesis on the ambient lift is used.'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--certificate-json', type=Path)
    args = parser.parse_args()
    started = perf_counter()
    certificate = compute_certificate()
    canonical = json.dumps(certificate, sort_keys=True, separators=(',', ':'), default=int)
    if args.certificate_json:
        args.certificate_json.parent.mkdir(parents=True, exist_ok=True)
        args.certificate_json.write_text(json.dumps(certificate, indent=2, sort_keys=True, default=int)+'\n')
    print(json.dumps({'status': 'PASS', 'seconds': round(perf_counter()-started, 3),
                      'certificate_sha256': hashlib.sha256(canonical.encode()).hexdigest()}))


if __name__ == '__main__':
    main()
