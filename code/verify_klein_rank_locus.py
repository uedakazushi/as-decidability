#!/usr/bin/env python3
"""Complete rank-two evaluation locus of the one-parameter Klein family.

as-decidability, 2026-12-10 / v0.12.
The support argument and a Pluecker-coordinate comparison reduce all
parameters to five rational values.  At every remaining candidate, all
eighty 3-by-3 minors are computed on all four projective strata, over QQ.
The input is reconstructed from the tracked family formula, never from a
previous certificate.  No numerical sampling or floating-point rank is
used.  The accompanying paper proves the all-parameter reduction and the
free-corner consequence; these are not inferred from the sample fibres.

Dependencies: SymPy and verify_klein_family.py (with its tracked imports).
"""

import argparse
import hashlib
import json
from itertools import combinations
from pathlib import Path
from time import perf_counter

import sympy as sp

from verify_klein_family import family_input


STAR = sp.Rational(36107, 31164)


def evaluation_matrix(relations, coordinates):
    """Evaluate the first argument; order the rows by Klein character."""
    ordered = sorted(relations, key=lambda item: item[0])
    assert [color for color, _ in ordered] == [0, 0, 1, 1, 2, 3]
    matrix = sp.Matrix.vstack(*[
        (sp.Matrix(4, 4, row).T * sp.Matrix(coordinates)).T
        for _, row in ordered
    ])
    coefficients = []
    for index, (color, _) in enumerate(ordered):
        coefficient_row = []
        for column in range(4):
            value = sp.cancel(matrix[index, column] / coordinates[column ^ color])
            assert not value.has(*coordinates)
            coefficient_row.append(value)
        coefficients.append(coefficient_row)
    return matrix, sp.Matrix(coefficients)


def primitive_polynomial(expression, variables):
    poly = sp.Poly(expression, *variables, domain=sp.QQ)
    _, integral = poly.clear_denoms(convert=True)
    _, primitive = integral.primitive()
    return primitive.as_expr()


def expected_chart_zero(position, parameter, coordinates):
    _, a, b, c = coordinates
    if position in (0, 2):
        return [sp.Integer(1)], 0
    if position == 1:
        if parameter == sp.Rational(1, 2):
            return [a, c, b**2-sp.Rational(1, 3)], 2
        if parameter == sp.Rational(14, 25):
            return [a, b, c**2-sp.Rational(1, 10)], 2
        assert parameter == STAR
        return [a**2-sp.Rational(2313578, 4896087),
                b**2-sp.Rational(100039, 176967),
                c-sp.Rational(1113, 1409)*a*b], 4
    assert position == 3
    if parameter == sp.Rational(4, 3):
        return [a, c, b**2-sp.Rational(1, 2)], 2
    if parameter == sp.Rational(25, 21):
        return [a, b, c**2-sp.Rational(5, 3)], 2
    assert parameter == STAR
    return [a**2-sp.Rational(7623, 5618),
            b**2-sp.Rational(497, 2809),
            c-sp.Rational(53, 21)*a*b], 4


def verify_fibre(matrix, position, parameter, t, coordinates):
    specialized = matrix.subs(t, parameter)
    assert not specialized.has(sp.zoo, sp.nan, sp.oo, sp.Float)
    expected, degree = expected_chart_zero(position, parameter, coordinates)
    charts = []
    for chart in range(4):
        substitution = {coordinates[i]: 0 for i in range(chart)}
        substitution[coordinates[chart]] = 1
        local = specialized.subs(substitution)
        variables = coordinates[chart+1:]
        expressions = [sp.expand(local.extract(rows, columns).det())
                       for rows in combinations(range(6), 3)
                       for columns in combinations(range(4), 3)]
        assert len(expressions) == 80
        if not variables:
            assert any(expression != 0 for expression in expressions)
            basis = [sp.Integer(1)]
        else:
            equations = [primitive_polynomial(expression, variables)
                         for expression in expressions if expression]
            groebner = sp.groebner(equations, *variables,
                                  domain=sp.QQ, order='grevlex')
            basis = list(groebner)
            wanted = expected if chart == 0 else [sp.Integer(1)]
            comparison = sp.groebner(wanted, *variables,
                                    domain=sp.QQ, order='grevlex')
            # Both ideal containments, in exact polynomial arithmetic.
            assert all(groebner.reduce(poly)[1] == 0 for poly in comparison)
            assert all(comparison.reduce(poly)[1] == 0 for poly in groebner)
            assert all(groebner.reduce(poly)[1] == 0 for poly in equations)
        if chart > 0 or degree == 0:
            assert basis == [1]
        charts.append({'first_nonzero_coordinate': chart,
                       'groebner_basis': [str(poly) for poly in basis]})

    if degree:
        # Every displayed point has rank exactly two.  A 2-by-2 minor
        # of rows 1,2 and columns 0,1 is a nonzero constant modulo its ideal.
        local = specialized.subs(coordinates[0], 1)
        point_ideal = sp.groebner(expected, *coordinates[1:],
                                 domain=sp.QQ, order='grevlex')
        lower_minor = point_ideal.reduce(local.extract([1, 2], [0, 1]).det())[1]
        assert lower_minor != 0 and not lower_minor.has(*coordinates)
    else:
        lower_minor = None
    return {'position': position, 'parameter': str(parameter),
            'degree': degree, 'reduced': True,
            'chart_zero_generators': [str(poly) for poly in expected],
            'rank_two_minor': str(lower_minor) if lower_minor is not None else None,
            'charts': charts}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--certificate-json', type=Path)
    args = parser.parse_args()
    started = perf_counter()
    t = sp.Symbol('t')
    coordinates = sp.symbols('x:4')
    _, relations, _ = family_input(t)
    pairs = list(combinations(range(4), 2))
    structural, fibres = [], []
    for position in range(4):
        matrix, coefficients = evaluation_matrix(relations[position], coordinates)
        diagonal = coefficients[:2, :]
        shifted = coefficients[2:4, :]
        minors_zero = [sp.factor(diagonal[:, list(pair)].det()) for pair in pairs]
        minors_one = [sp.factor(shifted[:, list(pair)].det()) for pair in pairs]
        if position < 2:
            expected = [3*t-5, 3*(2*t-1), 25*t-14, 21, 83, -9]
            candidates = [sp.Rational(1, 2), sp.Rational(14, 25), STAR]
        else:
            expected = [3*t-5, 5*(3*t-4), 21*t-25, 3, 6, 9]
            candidates = [sp.Rational(4, 3), sp.Rational(25, 21), STAR]
        assert all(sp.cancel(a-b) == 0 for a, b in zip(minors_zero, expected))

        # All one-coordinate supports have four nonzero shifted rows.
        # Supports of size three have two independent diagonal rows;
        # a thin row fills the missing column.  For supports of size two,
        # one of xor-2 or xor-3 moves the support outside itself.
        assert all(value != 0 and value.is_Rational
                   for value in coefficients[1, :])
        assert all(value != 0 and value.is_Rational
                   for value in coefficients[2, :])
        assert all(value != 0 and value.is_Rational
                   for value in coefficients[4:6, :])
        for support in combinations(range(4), 2):
            assert any({i ^ color for i in support} != set(support)
                       for color in (2, 3))
        assert all(value != 0 and value.is_Rational for value in minors_zero[3:])

        # For full support the two row planes must have proportional
        # Pluecker coordinates.  The 01 and 23 coordinate monomials
        # agree even after xor-1, so their ratios must be equal.
        ratio_01 = sp.cancel(minors_one[0]/minors_zero[0])
        ratio_23 = sp.cancel(minors_one[5]/minors_zero[5])
        obstruction = sp.cancel(ratio_01-ratio_23)
        numerator = sp.Poly(sp.fraction(obstruction)[0], t)
        assert numerator.monic() == sp.Poly(t-STAR, t)
        sign = 1 if position % 2 == 0 else -1
        assert sp.cancel(ratio_01-sign*sp.Rational(8275, 196)/(159*t-142)) == 0
        assert ratio_23 == sign
        structural.append({
            'position': position,
            'row_coefficients': [[str(value) for value in coefficients.row(i)]
                                 for i in range(6)],
            'diagonal_minors_01_02_03_12_13_23': list(map(str, minors_zero)),
            'pluecker_ratio_01': str(ratio_01),
            'pluecker_ratio_23': str(ratio_23),
            'full_support_parameter': str(STAR),
            'remaining_candidates': list(map(str, candidates))})
        for parameter in candidates:
            result = verify_fibre(matrix, position, parameter, t, coordinates)
            fibres.append(result)
            print(f'{perf_counter()-started:.2f}s: R{position}, t={parameter}: '
                  f'{result["degree"]} reduced rank-two points; all four charts checked',
                  flush=True)

    assert sum(record['degree'] for record in fibres) == 16
    bad_parameters = sorted({sp.Rational(record['parameter'])
                             for record in fibres if record['degree']})
    assert bad_parameters == sorted([sp.Rational(1, 2), sp.Rational(14, 25),
                                     sp.Rational(4, 3), sp.Rational(25, 21), STAR])
    certificate = {
        'parameter': 't', 'excluded_input_parameters': ['5/3', '142/159'],
        'rank_drop_parameters': list(map(str, bad_parameters)),
        'structural_reduction': structural, 'candidate_fibres': fibres,
        'scheme_scope': 'Every fibre of the rank-at-most-two projective locus; no claim about the total incidence scheme being reduced.',
        'scope': 'Exact QQ(t) support and Pluecker reduction plus QQ Groebner calculations. The paper proves the free-corner and exponential-growth implications.'}
    canonical = json.dumps(certificate, sort_keys=True, separators=(',', ':'))
    digest = hashlib.sha256(canonical.encode()).hexdigest()
    if args.certificate_json:
        args.certificate_json.parent.mkdir(parents=True, exist_ok=True)
        args.certificate_json.write_text(json.dumps(certificate, indent=2)+'\n')
    print(f'PASS {perf_counter()-started:.2f}s SHA256 {digest}', flush=True)


if __name__ == '__main__':
    main()
