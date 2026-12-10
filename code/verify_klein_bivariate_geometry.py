#!/usr/bin/env python3
"""Explicit elliptic quotient certificates on a two-dimensional Klein chart.

The tensor is constructed with U=[[u,2],[3,5]], V=[[2,3],[5,7]], and
S=S'=[[t,1],[5,3]].  This is an independent two-parameter input, not a
pullback of the previously certified curve.  Every determinant and full
relation-column identity is checked over QQ(u,t).  A rational point is
used only to choose a nonvanishing minor.

The output is a sufficient principal open.  Its complement is not asserted
to be the non-AS locus; in two parameters a gcd alone cannot certify that
several principal opens cover a prescribed open.

as-decidability, 2026-12-11 / v0.21.
"""

import argparse
import hashlib
from itertools import combinations, product
import json
from pathlib import Path
from time import perf_counter

import sympy as sp

import klein_bivariate_inputs as inputs
from klein_multivariate_certificates import MultivariateFactorRecorder
from klein_normal_open_inputs import nonzero_minor, relation_frame
import verify_klein_normal_pencil as normal
from verify_klein_elliptic_open import (
    exponents, signed_permutations, quadratic_ideal_degree_four,
)


def polynomial_relation_rows(relations, parameters, recorder):
    """Primitive polynomial rows, with every divided factor recorded."""
    result = []
    for position, component in enumerate(relations):
        rows = []
        for index, (color, row) in enumerate(component):
            values = [sp.cancel(value) for value in row]
            denominator = sp.lcm([sp.denom(value) for value in values])
            recorder.add_nonzero(
                denominator, f'bivariate graph relation denominator {position}/{index}')
            values = [sp.cancel(value*denominator) for value in values]
            divisor = sp.gcd_list(values)
            recorder.add_nonzero(
                divisor, f'bivariate graph relation row scale {position}/{index}')
            values = [sp.cancel(value/divisor) for value in values]
            for value in values:
                sp.Poly(value, *parameters, domain=sp.QQ)
            assert {a ^ b for (a, b), value in zip(product(range(4), repeat=2), values)
                    if value} == {color}
            rows.append((color, values))
        result.append(rows)
    return result


def evaluation_data(component, parameters, side):
    """Each homogeneous row has one coordinate in each evaluation column."""
    data = []
    for color, row in component:
        entries = []
        for column in range(4):
            a, b = (color ^ column, column) if side == 0 else (column, color ^ column)
            sign = (-1)**((a & 1)*(b >> 1))
            entries.append((color ^ column,
                            sp.Poly(sign*row[4*a+b], *parameters, domain=sp.QQ)))
        data.append(entries)
    return data


def minor_coefficients(data, size, parameters):
    """Exact determinant coefficients in the four projective coordinates."""
    output = []
    zero = sp.Poly(0, *parameters, domain=sp.QQ)
    for rows in combinations(range(8), size):
        for columns in combinations(range(4), size):
            coefficients = {}
            for permutation, sign in signed_permutations(size):
                exponent = [0]*4
                coefficient = sp.Poly(sign, *parameters, domain=sp.QQ)
                for row, address in zip(rows, permutation):
                    variable, value = data[row][columns[address]]
                    exponent[variable] += 1
                    coefficient *= value
                key = tuple(exponent)
                coefficients[key] = coefficients.get(key, zero)+coefficient
            output.append([coefficients.get(e, zero).as_expr() for e in exponents(size)])
    return sp.Matrix(output)


def diagonal_quadrics(quartics, parameters):
    """Recover the diagonal pencil from the actual quartic minor span."""
    field = sp.QQ.frac_field(*parameters)
    rank, annihilator = color_rank_and_nullspace(quartics, 4, parameters)
    assert rank == 19
    equations = []
    for monomial in exponents(2):
        columns = []
        for variable in range(4):
            exponent = list(monomial)
            exponent[variable] += 2
            columns.append(exponents(4).index(tuple(exponent)))
        equations.extend(annihilator[:, columns].tolist())
    kernel = sp.Matrix(equations).to_DM().convert_to(field).nullspace().to_Matrix()
    assert kernel.shape == (2, 4)
    output = []
    for row in kernel.tolist():
        denominator = sp.lcm([sp.denom(value) for value in row])
        values = [sp.cancel(value*denominator) for value in row]
        divisor = sp.gcd_list(values)
        primitive = [sp.factor(value/divisor) for value in values]
        for value in primitive:
            sp.Poly(value, *parameters, domain=sp.QQ)
        output.append(primitive)
    return output


def color_rank_and_nullspace(matrix, degree, parameters, with_kernel=True):
    """Exact linear algebra in the four independent Klein-color blocks.

    Monomials are assigned their XOR color.  A determinant row is homogeneous
    for that color, so separating blocks is a permutation of rows and columns,
    not a specialization or loss of equations.
    """
    field = sp.QQ.frac_field(*parameters)
    columns = [[] for _ in range(4)]
    for index, exponent in enumerate(exponents(degree)):
        color = 0
        for variable, power in enumerate(exponent):
            if power % 2:
                color ^= variable
        columns[color].append(index)
    row_colors = []
    for row in range(matrix.rows):
        support = {color for color in range(4)
                   if any(matrix[row, column] != 0 for column in columns[color])}
        assert len(support) <= 1
        row_colors.append(next(iter(support)) if support else None)
    rank, kernels = 0, []
    for color in range(4):
        rows = [row for row, row_color in enumerate(row_colors) if row_color == color]
        block = matrix[rows, columns[color]].to_DM().convert_to(field)
        rank += block.rank()
        if with_kernel:
            for vector in block.nullspace().to_Matrix().tolist():
                extended = [sp.Integer(0)]*matrix.cols
                for column, value in zip(columns[color], vector):
                    extended[column] = value
                kernels.append(extended)
    return rank, sp.Matrix(kernels) if with_kernel else None


def pencil_structure(quadrics, parameters):
    """The nine-line smooth-pencil condition and its branch cross-ratio."""
    u, t = parameters
    delta = ((3*t-5)*(3*t-4)*(25*t-14)*(2*t-u)*(5*t-2*u)
             *(3*u-10)*(5*u-7)*(25*u-28)*(21*t-25*u))

    def normalized_factors(expression):
        factors = set()
        for factor, _ in sp.factor_list(sp.Poly(expression, u, t, domain=sp.QQ))[1]:
            _, integral = factor.clear_denoms(convert=True)
            _, primitive = integral.primitive()
            if primitive.LC() < 0:
                primitive = -primitive
            factors.add(str(primitive.as_expr()))
        return factors

    actual_factors = set()
    for pencil in quadrics:
        for a, b in combinations(range(4), 2):
            actual_factors.update(normalized_factors(sp.Matrix(pencil)[:, [a, b]].det()))
    assert actual_factors == normalized_factors(delta)
    pencil = sp.Matrix(quadrics[0])
    minors = {pair: pencil[:, list(pair)].det() for pair in combinations(range(4), 2)}
    numerator = 29*(3*t-5)*(5*t-2*u)*(25*u-28)
    complement = (21*t-25*u)*(25*t-14)*(3*u-10)
    denominator = 415*(2*t-u)*(3*t-4)*(5*u-7)
    assert sp.expand(denominator-numerator-complement) == 0
    assert sp.cancel(minors[0, 1]*minors[2, 3]/(minors[0, 2]*minors[1, 3])
                     -numerator/denominator) == 0
    return {
        'smooth_pencil_product': str(delta),
        'smooth_pencil_factors': sorted(actual_factors),
        'branch_cross_ratio_numerator': str(numerator),
        'branch_cross_ratio_denominator': str(denominator),
        'branch_cross_ratio_complement_numerator': str(complement),
        'denominator_equals_numerator_plus_complement_verified': True,
        'scope': 'The displayed diagonal pencils are smooth precisely where this '
                 'nine-factor product is nonzero. The graph certificate also requires '
                 'its recorded pivot factors. No complete AS-locus assertion is made.'}


def compute_geometry(recorder, report=lambda _: None, *, normal_type='original'):
    assert normal_type in ('original', 'saturated')
    parameters, tensor = inputs.bivariate_tensor()
    assert tuple(parameters) == tuple(recorder.parameters)
    gram = sp.Matrix(16, 16, list(tensor))
    flip = [4*b+a for a, b in product(range(4), repeat=2)]
    matrices = [gram, gram[flip, :], gram.T, gram.T[flip, :]]
    relations, source_witnesses = [], []
    for position, matrix in enumerate(matrices):
        component, witness = relation_frame(
            matrix, recorder, f'bivariate original relation frame {position}')
        relations.append(component)
        source_witnesses.append(witness)
    families = (inputs.normal_families if normal_type == 'original'
                else inputs.saturated_normal_families)
    for selected in families(*parameters):
        relations = normal.add_quadratic_family(relations, selected)
    relations = polynomial_relation_rows(relations, parameters, recorder)
    normal.assert_relation_ranks_and_colors(relations, 8)
    for position in range(4):
        nonzero_minor(sp.Matrix([r for _, r in relations[position]]), 8, recorder,
                      f'bivariate eight graph relations {position}')
    report('all original relation columns and quotient relation frames verified')

    quartic_matrices, cubic_matrices = {}, {}
    for position, side in product(range(4), range(2)):
        data = evaluation_data(relations[position], parameters, side)
        quartic_matrices[position, side] = minor_coefficients(data, 4, parameters)
        cubic_matrices[position, side] = minor_coefficients(data, 3, parameters)
        report(f'bivariate graph {position}/{side}: polynomial minor coefficients expanded')
    quadrics = []
    for position in range(4):
        quadrics.append(diagonal_quadrics(quartic_matrices[position, 0], parameters))
        report(f'bivariate diagonal pencil {position}: recovered')
    report('all four bivariate diagonal quadratic pencils recovered')
    pencil_minors = []
    for position, pencil in enumerate(quadrics):
        minors = []
        for a, b in combinations(range(4), 2):
            determinant = sp.factor(sp.Matrix(pencil)[:, [a, b]].det())
            recorder.add_nonzero(
                determinant, f'bivariate smooth diagonal pencil {position}/{a}/{b}')
            minors.append({'columns': [a, b], 'determinant': str(determinant)})
        pencil_minors.append(minors)
    records = []
    for position, side in product(range(4), range(2)):
        curve = (position+side) % 4
        quartics = quartic_matrices[position, side]
        comparison = quadratic_ideal_degree_four(quadrics[curve])
        assert color_rank_and_nullspace(quartics, 4, parameters, False)[0] == 19
        assert color_rank_and_nullspace(comparison, 4, parameters, False)[0] == 19
        assert color_rank_and_nullspace(
            quartics.col_join(comparison), 4, parameters, False)[0] == 19
        quartic_witness = nonzero_minor(
            quartics, 19, recorder, f'bivariate quartic graph span {position}/{side}')
        cubic_witness = nonzero_minor(
            cubic_matrices[position, side], 20, recorder,
            f'bivariate cubic graph span {position}/{side}')
        records.append({'position': position, 'side': side, 'curve': curve,
                        'quartic_witness': quartic_witness, 'cubic_witness': cubic_witness,
                        'generic_joined_quartic_rank': 19})
        report(f'bivariate graph {position}/{side}: ranks 19 and 20 certified')
    return {'field': 'QQ(u,t)', 'normal_type': normal_type,
            'original_relation_identification_charts': source_witnesses,
            'diagonal_quadric_coefficients':
            [[[str(value) for value in row] for row in pencil] for pencil in quadrics],
            'diagonal_pencil_minors': pencil_minors,
            'pencil_structure': pencil_structure(quadrics, parameters),
            'projections': records,
            'scope': 'All eight projection schemes are smooth elliptic isomorphism graphs '
                     'on the recorded sufficient open; the section-algebra theorem supplies '
                     'Koszulity and the all-degree Hilbert series. This is not a complete '
                     'AS-locus computation.'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--certificate-json', type=Path)
    parser.add_argument('--base-u', default='1')
    parser.add_argument('--base-t', default='2')
    parser.add_argument('--pivot-ordering', default='natural')
    parser.add_argument('--selection-prime', type=int)
    parser.add_argument('--normal-type', choices=('original', 'saturated'), default='original')
    args = parser.parse_args()
    started = perf_counter()

    def report(message):
        print(f'{perf_counter()-started:.3f}s: {message}', flush=True)

    parameters = sp.symbols('u t')
    recorder = MultivariateFactorRecorder(
        parameters, base_point=(sp.Rational(args.base_u), sp.Rational(args.base_t)),
        ordering=args.pivot_ordering, selection_prime=args.selection_prime)
    geometric = compute_geometry(recorder, report, normal_type=args.normal_type)
    certificate = {'geometry': geometric, 'geometry_open': recorder.certificate()}
    canonical = json.dumps(certificate, sort_keys=True, separators=(',', ':'))
    digest = hashlib.sha256(canonical.encode()).hexdigest()
    if args.certificate_json:
        args.certificate_json.parent.mkdir(parents=True, exist_ok=True)
        args.certificate_json.write_text(json.dumps(certificate, indent=2, sort_keys=True)+'\n')
    print(json.dumps({'status': 'PASS', 'elapsed_seconds': round(perf_counter()-started, 3),
                      'mode': 'bivariate elliptic geometry', 'certificate_sha256': digest,
                      'geometry_open': certificate['geometry_open']}, indent=2))


if __name__ == '__main__':
    main()
