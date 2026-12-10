#!/usr/bin/env python3
"""Certify every two-normal quotient graph on the full nine-line complement.

All inputs are rebuilt from the original QQ(u,t) tensor.  Source and quotient
frames have denominators only along Delta.  The quartic coefficient matrices
split into four Klein-color blocks of ranks (7,4,4,4).  For each block, a few
actual minors generate the unit ideal after localizing at Delta.  Row factors
and determinant factors may be removed only when they are units there.

The rational point (0,2) and fixed shuffle seeds choose minor indices only.
No AS fiber, previously computed factor list, or Hilbert series is input.
Cubic coefficient ranks are unnecessary: a rank <= 2 point annihilates all
differentials of the maximal minors, contradicting a nonsingular quadric in
the recovered pencil.  Thus quartic ideal equality certifies the graphs.

as-decidability, 2026-12-11 / v0.22.
"""

import argparse
import hashlib
from itertools import product
import json
from pathlib import Path
import random
from time import perf_counter

import sympy as sp

import klein_bivariate_inputs as inputs
from klein_multivariate_certificates import MultivariateFactorRecorder
from klein_normal_open_inputs import nonzero_minor, relation_frame
import verify_klein_bivariate_geometry as geometry
import verify_klein_normal_pencil as normal
from verify_klein_elliptic_open import quadratic_ideal_degree_four


# Only choices of minors, not precomputed determinants or rank assertions.
# Each row corresponds to (position,side) in lexicographic order.
MINOR_SEED_COUNTS = (
    (5, 3, 3, 4), (3, 3, 3, 2),
    (3, 3, 3, 2), (3, 3, 3, 3),
    (5, 3, 4, 3), (3, 3, 2, 3),
    (3, 3, 2, 3), (3, 3, 3, 3),
)


def discriminant(parameters):
    u, t = parameters
    return ((3*t-5)*(3*t-4)*(25*t-14)*(2*t-u)*(5*t-2*u)
            *(3*u-10)*(5*u-7)*(25*u-28)*(21*t-25*u))


class Localization:
    """Exact removal of units in QQ[u,t,Delta^-1], with a factor witness."""

    def __init__(self, parameters):
        self.parameters = tuple(parameters)
        self.delta = discriminant(parameters)
        self.factors = [p.monic() for p, _ in sp.factor_list(
            sp.Poly(self.delta, *parameters, domain=sp.QQ))[1]]
        assert len(self.factors) == 9

    def strip_units(self, expression):
        polynomial = sp.Poly(expression, *self.parameters, domain=sp.QQ)
        assert not polynomial.is_zero
        original = polynomial
        powers = []
        for factor in self.factors:
            power = 0
            while polynomial.rem(factor).is_zero:
                polynomial = polynomial.exquo(factor)
                power += 1
            powers.append(power)
        scalar = polynomial.LC()
        primitive = polynomial.monic()
        recovered = primitive.mul_ground(scalar)
        for factor, power in zip(self.factors, powers):
            recovered *= factor**power
        assert recovered == original
        return primitive.as_expr(), {
            'rational_unit': str(scalar), 'delta_factor_powers': powers}

    def assert_unit(self, expression):
        remaining, witness = self.strip_units(expression)
        assert remaining == 1
        return witness


def polynomial_color_blocks(matrix, degree, localization):
    """Only permutations, Delta-unit row scalings, and duplicate deletions.

    Every omitted zero row is checked to be zero.  Every original nonzero row
    is a unit multiple of a retained row, with the complete correspondence
    recorded.  This is equality of row spans over the localized ring.
    """
    parameters = localization.parameters
    columns = [[] for _ in range(4)]
    for index, exponent in enumerate(geometry.exponents(degree)):
        color = 0
        for variable, power in enumerate(exponent):
            if power % 2:
                color ^= variable
        columns[color].append(index)
    for row in matrix.tolist():
        support = {c for c in range(4) if any(row[j] for j in columns[c])}
        assert len(support) <= 1
    output = []
    for color in range(4):
        rows, correspondence, lookup = [], [], {}
        for index, row in enumerate(matrix[:, columns[color]].tolist()):
            if not any(row):
                continue
            gcd = sp.gcd_list(row)
            remaining, _ = localization.strip_units(gcd)
            unit = sp.cancel(gcd/remaining)
            divided = tuple(sp.cancel(value/unit) for value in row)
            first = next(value for value in divided if value)
            scalar = sp.Poly(first, *parameters, domain=sp.QQ).LC()
            normalized = tuple(sp.expand(value/scalar) for value in divided)
            unit *= scalar
            witness = localization.assert_unit(unit)
            assert all(sp.cancel(a-unit*b) == 0 for a, b in zip(row, normalized))
            for value in normalized:
                sp.Poly(value, *parameters, domain=sp.QQ)
            if normalized not in lookup:
                lookup[normalized] = len(rows)
                rows.append(normalized)
            correspondence.append({
                'original_row': index, 'retained_row': lookup[normalized],
                'unit': str(sp.factor(unit)), 'unit_factorization': witness})
        output.append((sp.Matrix(rows), {
            'color': color, 'original_columns': columns[color],
            'shape': [len(rows), len(columns[color])],
            'row_correspondence': correspondence}))
    return output


def minor_indices(matrix, parameters, seed):
    """Rational pivot selection; the subsequent determinant is generic."""
    rng = random.Random(seed)
    rows, columns = list(range(matrix.rows)), list(range(matrix.cols))
    rng.shuffle(rows)
    rng.shuffle(columns)
    specialized = matrix[rows, columns].xreplace(
        dict(zip(parameters, (sp.Integer(0), sp.Integer(2)))))
    pivot_columns = list(specialized.rref()[1])
    pivot_rows = list(specialized[:, pivot_columns].T.rref()[1])
    assert len(pivot_columns) == len(pivot_rows)
    return [rows[i] for i in pivot_rows], [columns[j] for j in pivot_columns]


def certify_color_block(matrix, rank, count, localization):
    parameters = localization.parameters
    field = sp.QQ.frac_field(*parameters)
    assert matrix.to_DM().convert_to(field).rank() == rank
    residuals, witnesses = [], []
    for seed in range(count):
        rows, columns = minor_indices(matrix, parameters, seed)
        assert len(rows) == len(columns) == rank
        determinant = field.to_sympy(
            matrix[rows, columns].to_DM().convert_to(field).det())
        assert determinant != 0
        remaining, removed = localization.strip_units(determinant)
        residuals.append(remaining)
        witnesses.append({
            'seed': seed, 'rows': rows, 'columns': columns,
            'determinant': str(sp.factor(determinant)),
            'delta_unit': removed, 'remaining_factor': str(sp.factor(remaining))})
    # Rabinowitsch's equation encodes localization.  The Gröbner calculation
    # checks all closed points, including residual points of codimension two.
    z = sp.Symbol('z')
    equations = residuals + [1-z*localization.delta]
    groebner = sp.groebner(equations, z, *parameters, order='grevlex', domain=sp.QQ)
    assert list(groebner) == [1]
    return {'rank': rank, 'selected_minors': witnesses,
            'localized_minor_ideal_groebner_basis': ['1'],
            'localization_equation': str(1-z*localization.delta),
            'coefficient_field': 'QQ', 'monomial_order': 'grevlex',
            'variable_order': list(map(str, (z, *parameters)))}


def compute_certificate(report=lambda _: None):
    parameters, tensor = inputs.bivariate_tensor()
    localization = Localization(parameters)
    recorder = MultivariateFactorRecorder(parameters, base_point=(0, 2))
    gram = sp.Matrix(16, 16, list(tensor))
    flip = [4*b+a for a, b in product(range(4), repeat=2)]
    relations, source_witnesses = [], []
    for position, matrix in enumerate([gram, gram[flip, :], gram.T, gram.T[flip, :]]):
        component, witness = relation_frame(matrix, recorder, f'global source {position}')
        relations.append(component)
        source_witnesses.append(witness)
    for family in inputs.saturated_normal_families(*parameters):
        relations = normal.add_quadratic_family(relations, family)
    relations = geometry.polynomial_relation_rows(relations, parameters, recorder)
    normal.assert_relation_ranks_and_colors(relations, 8)
    quotient_witnesses = []
    for position in range(4):
        quotient_witnesses.append(nonzero_minor(
            sp.Matrix([row for _, row in relations[position]]), 8, recorder,
            f'global quotient relation frame {position}'))
    frame_open = recorder.certificate()
    for factor in frame_open['excluded_factors']:
        localization.assert_unit(sp.sympify(factor))
    report('source and eight-relation frames are valid on D(Delta)')
    quartics = {}
    for position, side in product(range(4), range(2)):
        data = geometry.evaluation_data(relations[position], parameters, side)
        quartics[position, side] = geometry.minor_coefficients(data, 4, parameters)
    pencils = [geometry.diagonal_quadrics(quartics[p, 0], parameters)
               for p in range(4)]
    pencil_structure = geometry.pencil_structure(pencils, parameters)
    report('four diagonal pencils recovered; smooth locus is D(Delta)')
    projection_records = []
    for index, (position, side) in enumerate(product(range(4), range(2))):
        matrix = quartics[position, side]
        curve = (position+side) % 4
        comparison = quadratic_ideal_degree_four(pencils[curve])
        assert geometry.color_rank_and_nullspace(
            comparison, 4, parameters, False)[0] == 19
        assert geometry.color_rank_and_nullspace(
            matrix.col_join(comparison), 4, parameters, False)[0] == 19
        color_records = []
        for color, (block, row_certificate) in enumerate(
                polynomial_color_blocks(matrix, 4, localization)):
            rank = (7, 4, 4, 4)[color]
            proof = certify_color_block(
                block, rank, MINOR_SEED_COUNTS[index][color], localization)
            color_records.append({'row_span_certificate': row_certificate, **proof})
        projection_records.append({
            'position': position, 'side': side, 'curve': curve,
            'generic_joined_quartic_rank': 19, 'colors': color_records})
        report(f'graph {position}/{side}: four localized minor ideals are unit')
    return {
        'field': 'QQ(u,t)', 'parameters': list(map(str, parameters)),
        'normal_type': 'saturated', 'domain': 'D(Delta_bi)',
        'delta': str(localization.delta),
        'ordered_monic_delta_factors': [str(f.as_expr()) for f in localization.factors],
        'source_witnesses': source_witnesses,
        'quotient_relation_witnesses': quotient_witnesses,
        'frame_open': frame_open,
        'diagonal_quadric_coefficients':
            [[[str(value) for value in row] for row in pencil] for pencil in pencils],
        'pencil_structure': pencil_structure,
        'projections': projection_records,
        'localized_ideal_count': 32,
        'selected_minor_count': sum(sum(row) for row in MINOR_SEED_COUNTS),
        'scope': 'All eight quotient projections are elliptic isomorphism graphs on '
                 'the full nine-line complement. The section-algebra theorem gives '
                 'the quotient Koszul property and Hilbert series. AS regularity of '
                 'the original algebra still requires separate finite algebra inputs.'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--certificate-json', type=Path)
    args = parser.parse_args()
    started = perf_counter()

    def report(message):
        print(f'{perf_counter()-started:.3f}s: {message}', flush=True)

    certificate = compute_certificate(report)
    canonical = json.dumps(certificate, sort_keys=True, separators=(',', ':'))
    digest = hashlib.sha256(canonical.encode()).hexdigest()
    if args.certificate_json:
        args.certificate_json.parent.mkdir(parents=True, exist_ok=True)
        args.certificate_json.write_text(json.dumps(certificate, indent=2, sort_keys=True)+'\n')
    print(json.dumps({'status': 'PASS', 'elapsed_seconds': round(perf_counter()-started, 3),
                      'certificate_sha256': digest,
                      'localized_ideal_count': certificate['localized_ideal_count'],
                      'selected_minor_count': certificate['selected_minor_count']}, indent=2))


if __name__ == '__main__':
    main()
