#!/usr/bin/env python3
"""Exact graph certificates for singular genus-one complete intersections.

The reusable graph test accepts an eight-dimensional space of bilinear
relations and a pencil of two quadrics. It compares the actual schemes on
all four affine projective charts; equality of reduced point sets is never
used. Rank <= 2 is excluded by the homogeneous cubic-minor ideal in degree
nine. This is the finite graph part of the paper's geometric incidence,
not an implementation of its universal existential elimination algorithm.

Examples cover irreducible nodal/cuspidal quartics and tangent conics, with
both ordinary multiplication and a nontrivial involutive Zhang twist.
All-degree Koszulity for arbitrary line-bundle sequences is proved in the
paper, independently of these finite calculations.

as-decidability, 2026-12-11 / v0.24.
"""

import argparse
import hashlib
from itertools import combinations, product
import json
from math import comb
from pathlib import Path
from time import perf_counter

import sympy as sp


X = sp.symbols('x0:4')


def exponents(degree, variables=4):
    if variables == 1:
        return [(degree,)]
    return [(first,)+rest for first in range(degree, -1, -1)
            for rest in exponents(degree-first, variables-1)]


def coefficient_rank(polynomials, degree):
    powers = exponents(degree)
    rows = [[sp.Poly(p, *X, domain=sp.QQ).coeff_monomial(power)
             for power in powers] for p in polynomials]
    return sp.Matrix(rows).to_DM().convert_to(sp.QQ).rank() if rows else 0


def bilinear_relations(quadrics, weights):
    """Inverse twist on the second tensor factor of commutative relations."""
    assert all(w in (-1, 1) for w in weights)
    rows = []
    for a, b in combinations(range(4), 2):
        row = [sp.Integer(0)]*16
        row[4*a+b] = sp.Rational(1, weights[b])
        row[4*b+a] = -sp.Rational(1, weights[a])
        rows.append(row)
    for q in quadrics:
        row = [sp.Integer(0)]*16
        for power, coefficient in sp.Poly(q, *X, domain=sp.QQ).terms():
            indices = [j for j, n in enumerate(power) for _ in range(n)]
            assert len(indices) == 2
            a, b = indices
            if a == b:
                row[4*a+a] += coefficient/weights[a]
            else:
                row[4*a+b] += coefficient/(2*weights[b])
                row[4*b+a] += coefficient/(2*weights[a])
        rows.append(row)
    matrix = sp.Matrix(rows)
    assert matrix.shape == (8, 16) and matrix.to_DM().rank() == 8
    return matrix


def evaluation_matrix(relations, side):
    if side == 0:
        return sp.Matrix([[sum(row[4*a+b]*X[a] for a in range(4))
                           for b in range(4)] for row in relations.tolist()])
    return sp.Matrix([[sum(row[4*a+b]*X[b] for b in range(4))
                       for a in range(4)] for row in relations.tolist()])


def minor_polynomials(matrix, size):
    """All minors, retaining one representative of each nonzero scalar class."""
    answer = set()
    for rows in combinations(range(matrix.rows), size):
        for columns in combinations(range(matrix.cols), size):
            p = sp.Poly(matrix.extract(rows, columns).det(), *X, domain=sp.QQ)
            if p:
                answer.add(p.monic().as_expr())
    return sorted(answer, key=sp.default_sort_key)


def homogeneous_quotient_dimension(polynomials, degree):
    """Exact Hilbert component via standard monomials of a QQ Groebner basis."""
    basis = sp.groebner(polynomials, *X, order='grevlex', domain=sp.QQ)
    leading = [p.LM(order=basis.order).exponents for p in basis.polys]
    dimension = sum(not any(all(a >= b for a, b in zip(power, term))
                            for term in leading) for power in exponents(degree))
    return dimension, basis


def affine_basis(polynomials, chart):
    variables = tuple(x for i, x in enumerate(X) if i != chart)
    return sp.groebner([p.subs(X[chart], 1) for p in polynomials],
                      *variables, order='lex', domain=sp.QQ)


def graph_projection_certificate(relations, quadrics, side):
    """Return exact projection tests, without assuming that they succeed."""
    assert relations.shape == (8, 16) and relations.to_DM().rank() == 8
    assert side in (0, 1) and len(quadrics) == 2
    matrix = evaluation_matrix(relations, side)
    cubics = minor_polynomials(matrix, 3)
    quartics = minor_polynomials(matrix, 4)
    defect, cubic_basis = homogeneous_quotient_dimension(cubics, 9)
    charts = []
    for chart in range(4):
        actual = affine_basis(quartics, chart)
        expected = affine_basis(quadrics, chart)
        lower = affine_basis(cubics, chart)
        equal = actual.polys == expected.polys
        unit = len(lower.polys) == 1 and lower.polys[0].as_expr() == 1
        charts.append({'chart': chart, 'scheme_ideal_equal': equal,
                       'cubic_ideal_unit': unit,
                       'actual_quartic_ideal_basis': [str(p.as_expr()) for p in actual.polys],
                       'expected_curve_ideal_basis': [str(p.as_expr()) for p in expected.polys]})
    ideal_four = [q*sp.prod(x**n for x, n in zip(X, power))
                 for q, power in product(quadrics, exponents(2))]
    cubic_rank = coefficient_rank(cubics, 3)
    quartic_rank = coefficient_rank(quartics, 4)
    joint_rank = coefficient_rank(quartics+ideal_four, 4)
    return {'projection_side': side,
            'relation_rank': int(relations.to_DM().rank()),
            'cubic_minor_rank_in_degree_three': int(cubic_rank),
            'quartic_minor_rank': int(quartic_rank),
            'joint_quartic_curve_rank': int(joint_rank),
            'homogeneous_cubic_ideal_basis': [str(p.as_expr()) for p in cubic_basis.polys],
            'degree_nine_target_dimension': comb(12, 3),
            'degree_nine_image_rank': comb(12, 3)-defect,
            'degree_nine_quotient_dimension': defect,
            'degree_nine_method': 'exact standard monomials of a homogeneous Groebner basis',
            'affine_charts': charts,
            'graph_projection_certified': defect == 0 and all(c['scheme_ideal_equal'] for c in charts),
            'fast_quartic_span_condition': quartic_rank == joint_rank == 19}


def quadric_matrix(q, variables):
    return sp.hessian(q, variables)/2


def curve_inputs():
    z, x, y, w = X
    return {
        'irreducible_node': (z*w-x*x, y*y-x*w+3*z*x-2*z*z),
        'irreducible_cusp': (z*w-x*x, y*y-x*w),
        'two_tangent_conics': (z*x, y*y+w*(z+x)),
    }


def geometry_certificate(name, quadrics):
    z, x, y, w = X
    f, g = quadrics
    assert sp.gcd(f, g) == 1
    if name == 'two_tangent_conics':
        determinants = [sp.factor(quadric_matrix(g.subs(z, 0), (x, y, w)).det()),
                        sp.factor(quadric_matrix(g.subs(x, 0), (z, y, w)).det())]
        assert determinants == [-sp.Rational(1, 4)]*2
        assert sp.expand(g.subs({z: 0, x: 0})) == y*y
        parameter = sp.Symbol('a')
        determinant = sp.factor(quadric_matrix(g+parameter*f, X).det())
        assert determinant == parameter/4
        return {'component_plane_conic_determinants': list(map(str, determinants)),
                'intersection_binary_quadric': str(y*y),
                'intersection_length': 2,
                'pencil_determinant': str(determinant),
                'singularity': 'two smooth branches with common length-two intersection'}
    affine = sp.expand(g.subs({z: 1, w: x*x}))
    if name == 'irreducible_node':
        assert affine == y*y-x**3+3*x-2
        local = sp.expand(affine.subs(x, x+1))
        tangent_cone = y*y-3*x*x
        assert local == tangent_cone-x**3
    else:
        assert affine == y*y-x**3
        local, tangent_cone = affine, y*y
    # y^2 minus a degree-three polynomial is irreducible even over C[x,y]:
    # an odd-degree polynomial cannot be a square in C[x].
    assert sp.Poly(y*y-affine, x).degree() == 3
    jacobian = sp.Matrix([[sp.diff(q, coordinate).subs({z: 0, x: 0, y: 0, w: 1})
                          for coordinate in X] for q in quadrics])
    assert jacobian.rank() == 2
    return {'affine_equation': str(affine), 'local_equation': str(local),
            'tangent_cone': str(tangent_cone), 'infinity_jacobian_rank': 2,
            'integrality_certificate': 'monic quadratic in y, odd cubic x-degree; no component at infinity'}


def compute_certificate(report=lambda _: None):
    cases = []
    for name, quadrics in curve_inputs().items():
        geometry = geometry_certificate(name, quadrics)
        for twist in (False, True):
            weights = (1, 1, -1, 1) if twist else (1, 1, 1, 1)
            substitution = {x: w*x for x, w in zip(X, weights)}
            assert all(sp.expand(q.xreplace(substitution)-q) == 0 for q in quadrics)
            relations = bilinear_relations(quadrics, weights)
            projections = [graph_projection_certificate(relations, quadrics, side) for side in (0, 1)]
            assert all(p['graph_projection_certified'] and p['fast_quartic_span_condition'] for p in projections)
            assert all(p['cubic_minor_rank_in_degree_three'] == 20 for p in projections)
            cases.append({'curve': name, 'quadrics': list(map(str, quadrics)),
                          'zhang_twist_weights': weights, 'geometry': geometry,
                          'relations': [[str(c) for c in row] for row in relations.tolist()],
                          'projections': projections})
            report(f'{name}, involutive twist={twist}: both scheme projections certified')

    # General cubic-ideal bound is sharp, although no claim of optimality
    # for the narrower determinantal class is made.
    pure_cubics = [x**3 for x in X]
    d8, _ = homogeneous_quotient_dimension(pure_cubics, 8)
    d9, _ = homogeneous_quotient_dimension(pure_cubics, 9)
    assert (d8, d9) == (1, 0)
    # A genuine rank-drop matrix must fail the degree-nine test.
    bad = sp.diag(*X).col_join(sp.zeros(4, 4))
    bad_defect, _ = homogeneous_quotient_dimension(minor_polynomials(bad, 3), 9)
    assert bad_defect > 0 and bad.subs({X[0]: 1, X[1]: 0, X[2]: 0, X[3]: 0}).rank() == 1
    f, g = curve_inputs()['irreducible_cusp']
    # These ideals have the same geometric points and different scheme structures.
    assert affine_basis([f, g*g], 0).polys != affine_basis([f, g], 0).polys
    return {'field': 'QQ', 'cases': cases,
            'cubic_ideal_bound_example': {'degree_eight_defect': d8, 'degree_nine_defect': d9},
            'negative_rank_drop_example': {'degree_nine_defect': bad_defect, 'rank_at_coordinate_point': 1},
            'nonreduced_control': 'The chart ideals (f,g^2) and (f,g) are distinguished.',
            'scope': 'Finite geometric inputs only. Arbitrary line-bundle sequences and AS recognition use the separate paper proofs.'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--certificate-json', type=Path)
    args = parser.parse_args()
    started = perf_counter()
    certificate = compute_certificate(lambda m: print(f'{perf_counter()-started:.3f}s: {m}', flush=True))
    canonical = json.dumps(certificate, sort_keys=True, separators=(',', ':'))
    if args.certificate_json:
        args.certificate_json.parent.mkdir(parents=True, exist_ok=True)
        args.certificate_json.write_text(json.dumps(certificate, indent=2, sort_keys=True)+'\n')
    print(json.dumps({'status': 'PASS', 'elapsed_seconds': round(perf_counter()-started, 3),
                      'certificate_sha256': hashlib.sha256(canonical.encode()).hexdigest()}, indent=2))


if __name__ == '__main__':
    main()
