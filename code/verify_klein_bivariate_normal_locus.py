#!/usr/bin/env python3
"""Global cubic ranks and normal-family identities on D(Delta_bi).

Each of the sixteen raw degree-three relation-color matrices is 12 by 16
of rank 11.  An actual 11-minor with only Delta factors is exhibited for
each.  Normality is then checked by explicit relation-row membership,
with denominators only along Delta; no AS assumption is used.  The shift
and its action on both normal families are similarly verified in degree2.
Commutation follows algebraically from normality and shift invariance.

as-decidability, 2026-12-11 / v0.22.
"""

import argparse
import hashlib
from itertools import product
import json
from pathlib import Path
from time import perf_counter

import sympy as sp

import klein_bivariate_inputs as inputs
from klein_multivariate_certificates import MultivariateFactorRecorder
from klein_normal_open_inputs import relation_frame
import verify_klein_bivariate_geometry as geometry
from verify_klein_bivariate_graph_locus import Localization, minor_indices


WORDS2 = tuple(product(range(4), repeat=2))
WORDS3 = tuple(product(range(4), repeat=3))


def ambient_frames(parameters, tensor, localization):
    recorder = MultivariateFactorRecorder(parameters, base_point=(0, 2))
    gram = sp.Matrix(16, 16, list(tensor))
    flip = [4*b+a for a, b in WORDS2]
    relations, witnesses = [], []
    for position, matrix in enumerate([gram, gram[flip, :], gram.T, gram.T[flip, :]]):
        component, witness = relation_frame(matrix, recorder, f'normal source {position}')
        relations.append(component)
        witnesses.append(witness)
    relations = geometry.polynomial_relation_rows(relations, parameters, recorder)
    for factor in recorder.certificate()['excluded_factors']:
        localization.assert_unit(sp.sympify(factor))
    return relations, witnesses, recorder


def cubic_relation_block(relations, position, color):
    words = [word for word in WORDS3 if word[0] ^ word[1] ^ word[2] == color]
    addresses = {word: index for index, word in enumerate(words)}
    rows = []
    for offset in (0, 1):
        for relation_color, coefficients in relations[(position+offset) % 4]:
            letter = relation_color ^ color
            row = [sp.Integer(0)]*len(words)
            for (a, b), value in zip(WORDS2, coefficients):
                if value:
                    word = (a, b, letter) if offset == 0 else (letter, a, b)
                    row[addresses[word]] = value
            rows.append(row)
    matrix = sp.Matrix(rows)
    assert matrix.shape == (12, 16)
    return words, matrix


def row_membership(vector, matrix, rows, columns, field, localization):
    """Solve on an invertible minor and check every remaining coordinate."""
    minor = matrix[rows, columns].to_DM().convert_to(field)
    determinant = field.to_sympy(minor.det())
    localization.assert_unit(determinant)
    coefficients = (vector[:, columns].to_DM().convert_to(field)*minor.inv()).to_Matrix()
    difference = (coefficients.to_DM().convert_to(field)
                  * matrix[rows, :].to_DM().convert_to(field)
                  - vector.to_DM().convert_to(field))
    assert difference.is_zero_matrix
    for value in coefficients:
        localization.assert_unit(sp.denom(sp.cancel(value)))
    return [str(sp.cancel(value)) for value in coefficients]


def shifted_form(form, position):
    return {(a ^ (position % 2), b ^ ((position+1) % 2)): value
            for (a, b), value in form.items()}


def form_vector(form, words):
    return sp.Matrix([[form.get(word, sp.Integer(0)) for word in words]])


def compute_certificate(report=lambda _: None):
    parameters, tensor = inputs.bivariate_tensor()
    field = sp.QQ.frac_field(*parameters)
    localization = Localization(parameters)
    relations, source_witnesses, recorder = ambient_frames(parameters, tensor, localization)
    cubic, cubic_witnesses = {}, []
    for position, color in product(range(4), repeat=2):
        words, matrix = cubic_relation_block(relations, position, color)
        assert matrix.to_DM().convert_to(field).rank() == 11
        seed = 1 if (position, color) == (1, 1) else 0
        rows, columns = minor_indices(matrix, parameters, seed)
        assert len(rows) == len(columns) == 11
        determinant = field.to_sympy(matrix[rows, columns].to_DM().convert_to(field).det())
        unit = localization.assert_unit(determinant)
        cubic[position, color] = (words, matrix, rows, columns)
        cubic_witnesses.append({
            'position': position, 'color': color, 'shape': [12, 16],
            'generic_rank': 11, 'seed': seed, 'rows': rows, 'columns': columns,
            'determinant': str(sp.factor(determinant)), 'unit_factorization': unit})
    report('sixteen cubic relation blocks have global rank eleven on D(Delta)')
    # Source frames already identify the actual relation spaces.  The following
    # square submatrices give explicit row membership in those spaces.
    degree_two_frames = []
    for position in range(4):
        matrix = sp.Matrix([row for _, row in relations[position]])
        columns = recorder.pivot_indices(matrix)
        assert len(columns) == 6
        rows = list(range(6))
        determinant = field.to_sympy(matrix[:, columns].to_DM().convert_to(field).det())
        localization.assert_unit(determinant)
        degree_two_frames.append((matrix, rows, columns))
    selected = inputs.saturated_normal_families(*parameters)
    shift_relations, shift_normals, normality = [], [], []
    for position in range(4):
        target_matrix, target_rows, target_columns = degree_two_frames[(position+2) % 4]
        for index, (_, row) in enumerate(relations[position]):
            form = dict(zip(WORDS2, row))
            vector = form_vector(shifted_form(form, position), WORDS2)
            coefficients = row_membership(vector, target_matrix, target_rows,
                                          target_columns, field, localization)
            shift_relations.append({'position': position, 'relation': index,
                                    'coefficients': coefficients})
        for family_index, family in enumerate(selected):
            shifted = shifted_form(family[position], position)
            vector = form_vector(shifted, WORDS2)-form_vector(family[(position+2) % 4], WORDS2)
            coefficients = row_membership(vector, target_matrix, target_rows,
                                          target_columns, field, localization)
            shift_normals.append({'position': position, 'family': family_index,
                                  'coefficients': coefficients})
            for letter in range(4):
                difference = {}
                for word, value in family[(position+1) % 4].items():
                    address = (letter,)+word
                    difference[address] = difference.get(address, 0)+value
                for word, value in family[position].items():
                    address = word+(letter ^ (position % 2),)
                    difference[address] = difference.get(address, 0)-value
                difference = {word: sp.expand(value) for word, value in difference.items()
                              if sp.expand(value) != 0}
                colors = {word[0] ^ word[1] ^ word[2] for word in difference}
                assert len(colors) <= 1
                color = next(iter(colors)) if colors else 0
                words, matrix, rows, columns = cubic[position, color]
                vector = form_vector(difference, words)
                coefficients = row_membership(vector, matrix, rows, columns, field, localization)
                normality.append({'position': position, 'family': family_index,
                                  'letter': letter, 'color': color,
                                  'relation_rows': rows, 'coefficients': coefficients})
    report('shift preservation, both shift-invariant families, and all32 normal identities verified')
    return {
        'field': 'QQ(u,t)', 'domain': 'D(Delta_bi)',
        'delta': str(localization.delta),
        'ordered_monic_delta_factors': [str(f.as_expr()) for f in localization.factors],
        'source_witnesses': source_witnesses,
        'cubic_relation_witnesses': cubic_witnesses,
        'ambient_dimensions_through_three': [[1, 4, 10, 20]]*4,
        'dual_dimensions_through_three': [[1, 4, 6, 4]]*4,
        'shift_relation_membership': shift_relations,
        'shift_normal_membership': shift_normals,
        'normality_membership': normality,
        'commutation_deduction': 'a*q=q*sigma(a) for every arrow and sigma(q0)=q0 '
                                 'imply q0*q1=q1*sigma(q0)=q1*q0.',
        'scope': 'Constant cubic dimensions and global normal identities only. '
                 'Higher AS recognition uses the separate quotient-geometry and '
                 'finite Frobenius certificates.'}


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
                      'cubic_block_count': len(certificate['cubic_relation_witnesses']),
                      'normality_identity_count': len(certificate['normality_membership'])}, indent=2))


if __name__ == '__main__':
    main()
