#!/usr/bin/env python3
"""An explicit open elliptic/normal certificate for the same-completion curve.

All eight graph projections are verified over QQ(t). Selected coefficient
minors and the finite normal-input charts produce a sufficient polynomial
P avoiding the chosen rational base point (2 by default).
The proof of AS regularity on D(P) is in the paper;
no previously known AS point or all-degree Hilbert series is an input.

as-decidability, 2026-12-10 / v0.20.
"""
import argparse
from functools import lru_cache
import hashlib
from itertools import combinations, permutations, product
import json
from pathlib import Path
from time import perf_counter

import sympy as sp

import verify_klein_center_obstruction as obstruction
import verify_klein_normal_pencil as normal
from klein_normal_open_inputs import (
    FactorRecorder, nonzero_minor, relation_frame, compute_open_inputs,
)


@lru_cache(None)
def exponents(degree):
    return tuple(reversed([e for e in product(range(degree+1), repeat=4)
                           if sum(e) == degree]))


@lru_cache(None)
def signed_permutations(size):
    return tuple((p, (-1)**sum(a > b for i, a in enumerate(p) for b in p[i+1:]))
                 for p in permutations(range(size)))


def polynomial_relation_rows(relations, parameter, recorder):
    result = []
    for position, component in enumerate(relations):
        rows = []
        for index, (color, row) in enumerate(component):
            values = [sp.cancel(v) for v in row]
            denominator = sp.lcm([sp.denom(v) for v in values])
            recorder.add_nonzero(denominator, f'graph relation denominator {position}/{index}')
            values = [sp.cancel(v*denominator) for v in values]
            divisor = sp.gcd_list(values)
            recorder.add_nonzero(divisor, f'graph relation row scale {position}/{index}')
            values = [sp.cancel(v/divisor) for v in values]
            assert all(sp.Poly(v, parameter).is_univariate for v in values)
            assert {a ^ b for (a, b), value in zip(product(range(4), repeat=2), values)
                    if value} == {color}
            rows.append((color, values))
        result.append(rows)
    return result


def evaluation_data(component, parameter, side):
    """Each homogeneous row has one variable in each evaluation column."""
    data = []
    for color, row in component:
        entries = []
        for column in range(4):
            a, b = (color ^ column, column) if side == 0 else (column, color ^ column)
            sign = (-1)**((a & 1)*(b >> 1))
            entries.append((color ^ column, sp.Poly(sign*row[4*a+b], parameter, domain=sp.QQ)))
        data.append(entries)
    return data


def minor_coefficients(data, size, parameter):
    """Exact determinants, grouped by the four-variable monomial exponent."""
    output = []
    zero = sp.Poly(0, parameter, domain=sp.QQ)
    for rows in combinations(range(8), size):
        for columns in combinations(range(4), size):
            coefficients = {}
            for permutation, sign in signed_permutations(size):
                exponent = [0]*4
                coefficient = sp.Poly(sign, parameter, domain=sp.QQ)
                for row, address in zip(rows, permutation):
                    variable, value = data[row][columns[address]]
                    exponent[variable] += 1
                    coefficient *= value
                key = tuple(exponent)
                coefficients[key] = coefficients.get(key, zero)+coefficient
            output.append([coefficients.get(e, zero).as_expr() for e in exponents(size)])
    return sp.Matrix(output)


def diagonal_quadrics(quartics, parameter):
    """Recover quadrics whose products with every quadratic lie in the span."""
    matrix = quartics.to_DM().convert_to(sp.QQ.frac_field(parameter))
    assert matrix.rank() == 19
    annihilator = matrix.nullspace().to_Matrix()
    equations = []
    for monomial in exponents(2):
        columns = []
        for variable in range(4):
            exponent = list(monomial)
            exponent[variable] += 2
            columns.append(exponents(4).index(tuple(exponent)))
        equations.extend(annihilator[:, columns].tolist())
    kernel = sp.Matrix(equations).to_DM().convert_to(sp.QQ.frac_field(parameter)).nullspace().to_Matrix()
    assert kernel.shape == (2, 4)
    output = []
    for row in kernel.tolist():
        denominator = sp.lcm([sp.denom(v) for v in row])
        values = [sp.cancel(v*denominator) for v in row]
        divisor = sp.gcd_list(values)
        primitive = [sp.factor(v/divisor) for v in values]
        # Generic joined-rank identities specialize without additional chart
        # exclusions only because these actual output quadrics are polynomial.
        assert all(sp.Poly(v, parameter, domain=sp.QQ).is_univariate for v in primitive)
        output.append(primitive)
    return output


def quadratic_ideal_degree_four(quadrics):
    result = []
    for quadric in quadrics:
        for monomial in exponents(2):
            row = [sp.Integer(0)]*len(exponents(4))
            for variable, value in enumerate(quadric):
                exponent = list(monomial)
                exponent[variable] += 2
                row[exponents(4).index(tuple(exponent))] += value
            result.append(row)
    return sp.Matrix(result)


def compute_geometry(recorder, report=lambda _: None):
    parameter, tensor = obstruction.same_completion_curve()
    gram = sp.Matrix(16, 16, list(tensor))
    # Identify every original relation column with this frame on the recorded
    # open. A generic columnspace alone would not certify its specializations.
    flip = [4*b+a for a, b in product(range(4), repeat=2)]
    matrices = [gram, gram[flip, :], gram.T, gram.T[flip, :]]
    relations, source_witnesses = [], []
    for position, matrix in enumerate(matrices):
        component, witness = relation_frame(
            matrix, recorder, f'geometric original relation frame {position}')
        relations.append(component)
        source_witnesses.append(witness)
    for selected in normal.normal_families(parameter):
        relations = normal.add_quadratic_family(relations, selected)
    relations = polynomial_relation_rows(relations, parameter, recorder)
    normal.assert_relation_ranks_and_colors(relations, 8)
    for position in range(4):
        nonzero_minor(sp.Matrix([r for _, r in relations[position]]), 8, recorder,
                      f'eight graph relations {position}')
    quartic_matrices, cubic_matrices = {}, {}
    for position, side in product(range(4), range(2)):
        data = evaluation_data(relations[position], parameter, side)
        quartic_matrices[position, side] = minor_coefficients(data, 4, parameter)
        cubic_matrices[position, side] = minor_coefficients(data, 3, parameter)
    quadrics = [diagonal_quadrics(quartic_matrices[p, 0], parameter) for p in range(4)]
    report('all four generic diagonal quadratic pencils recovered')
    for position, pencil in enumerate(quadrics):
        for a, b in combinations(range(4), 2):
            determinant = sp.Matrix(pencil)[:, [a, b]].det()
            recorder.add_nonzero(determinant, f'smooth diagonal pencil {position}/{a}/{b}')
    records = []
    for position, side in product(range(4), range(2)):
        curve = (position+side) % 4
        quartics = quartic_matrices[position, side]
        comparison = quadratic_ideal_degree_four(quadrics[curve])
        assert quartics.to_DM().rank() == 19
        assert comparison.to_DM().rank() == 19
        assert quartics.col_join(comparison).to_DM().rank() == 19
        quartic_witness = nonzero_minor(quartics, 19, recorder,
                                       f'quartic graph span {position}/{side}')
        # Smooth complete intersection guarantees dim I(E)_4=19 on this open.
        cubic_witness = nonzero_minor(cubic_matrices[position, side], 20, recorder,
                                     f'cubic graph span {position}/{side}')
        records.append({'position': position, 'side': side, 'curve': curve,
                        'quartic_witness': quartic_witness, 'cubic_witness': cubic_witness,
                        'generic_joined_quartic_rank': 19})
        report(f'generic graph {position}/{side}: ranks 19 and 20 certified')
    return {'field': 'QQ(t)', 'original_relation_identification_charts': source_witnesses,
            'diagonal_quadric_coefficients':
            [[[str(v) for v in row] for row in pencil] for pencil in quadrics],
            'projections': records,
            'scope': 'All eight projection schemes are smooth elliptic isomorphism graphs '
                     'on the recorded sufficient open; the section-algebra theorem supplies '
                     'Koszulity and the all-degree Hilbert series.'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--certificate-json', type=Path)
    parser.add_argument('--geometry-only', action='store_true')
    parser.add_argument('--base-point', default='2')
    parser.add_argument('--pivot-ordering', default='natural',
                        help='natural, reverse, or shuffle:SEED')
    parser.add_argument('--selection-prime', type=int)
    parser.add_argument('--injection-mode', choices=('minors', 'dimensions'), default='minors')
    args = parser.parse_args()
    started = perf_counter()
    def report(message):
        print(f'{perf_counter()-started:.3f}s: {message}', flush=True)
    t = sp.Symbol('t')
    options = {'base_point': sp.Rational(args.base_point),
               'ordering': args.pivot_ordering,
               'selection_prime': args.selection_prime}
    recorder = FactorRecorder(t, **options)
    geometric = compute_geometry(recorder, report)
    geometric_open = recorder.certificate()
    certificate = {'geometry': geometric, 'geometry_open': geometric_open}
    if not args.geometry_only:
        parameter, finite = compute_open_inputs(report, **options,
                                               injection_mode=args.injection_mode)
        assert parameter == t
        certificate['finite_inputs'] = finite
        # The finite-input certificate's excluded factors already include all
        # exact source, quotient and injection-chart requirements.
        for factor in finite['excluded_factors']:
            recorder.add_nonzero(sp.sympify(factor, locals={'t': t}), 'finite normal-input chart')
    certificate['recognition_open'] = recorder.certificate()
    certificate['scope'] = ('Sufficient explicit AS open on the same-completion curve. '
                            'Excluded roots are not declared non-AS. Full classification '
                            'and unrestricted candidate-space openness are not claimed.'
                            if not args.geometry_only else 'Only the elliptic quotient open.')
    canonical = json.dumps(certificate, sort_keys=True, separators=(',', ':'))
    digest = hashlib.sha256(canonical.encode()).hexdigest()
    if args.certificate_json:
        args.certificate_json.parent.mkdir(parents=True, exist_ok=True)
        args.certificate_json.write_text(json.dumps(certificate, indent=2, sort_keys=True)+'\n')
    print(json.dumps({'status': 'PASS', 'elapsed_seconds': round(perf_counter()-started, 3),
                      'mode': 'geometry' if args.geometry_only else 'full independent AS open',
                      'certificate_sha256': digest,
                      'recognition_open': certificate['recognition_open']}, indent=2))


if __name__ == '__main__':
    main()
