#!/usr/bin/env python3
"""Global finite Frobenius dual on the smooth nine-line open.

Uses raw tensor contractions, actual small minors over QQ(u,t), and
localized QQ Groebner unit-ideal checks.  The independent raw cubic
relation calculation supplies dim K3=4; it is not inferred from AS
regularity.  K4 is checked by four color blocks of at most eight columns.

as-decidability, 2026-12-11 / v0.22.
"""

import argparse
from functools import cache
import hashlib
from itertools import product
import json
from pathlib import Path
from random import Random
from time import perf_counter

import sympy as sp

from klein_bivariate_inputs import bivariate_tensor
from klein_multivariate_certificates import MultivariateFactorRecorder
from klein_normal_open_inputs import relation_frame
from verify_klein_bivariate_graph_locus import Localization


def boundary_factors(parameters):
    u, t = parameters
    return (3*t-5, 3*t-4, 25*t-14, 2*t-u, 5*t-2*u,
            3*u-10, 5*u-7, 25*u-28, 21*t-25*u)


@cache
def localization_for(parameters):
    return Localization(parameters)


@cache
def remove_boundary_factors(expression, parameters):
    return localization_for(tuple(parameters)).strip_units(expression)[0]


def simplify_rows(matrix, parameters):
    """Only divide factors known to be units on D(Delta)."""
    rows = []
    seen = set()
    for row in matrix.tolist():
        if not any(row):
            continue
        row = [sp.cancel(value) for value in row]
        denominator = sp.lcm([sp.denom(value) for value in row])
        assert remove_boundary_factors(denominator, parameters) == 1
        row = [sp.cancel(value*denominator) for value in row]
        common = sp.gcd_list(row)
        unit = sp.cancel(common/remove_boundary_factors(common, parameters))
        row = tuple(sp.cancel(value/unit) for value in row)
        leading = next(value for value in row if value)
        scalar = sp.Poly(leading, *parameters, domain=sp.QQ).LC()
        row = tuple(value/scalar for value in row)
        if row not in seen:
            rows.append(row)
            seen.add(row)
    return sp.Matrix(rows) if rows else sp.zeros(0, matrix.cols)


def rank_cover(matrix, rank, parameters, report=lambda _: None):
    """Prove rank at least rank on D(Delta), recording the actual minors."""
    matrix = simplify_rows(matrix, parameters)
    base = matrix.subs(dict(zip(parameters, (0, 2))))
    assert base.to_DM().rank() == rank
    delta = sp.prod(boundary_factors(parameters))
    z = sp.Dummy('localizer')
    records, residual = [], []
    for seed in range(12):
        row_order, column_order = list(range(matrix.rows)), list(range(matrix.cols))
        if seed:
            rng = Random(seed)
            rng.shuffle(row_order)
            rng.shuffle(column_order)
        specialized = base[row_order, column_order].to_DM()
        columns = [column_order[j] for j in specialized.rref()[1][:rank]]
        rows = [row_order[j] for j in base[row_order, columns].T.to_DM().rref()[1][:rank]]
        assert len(rows) == len(columns) == rank
        determinant = sp.factor(matrix[rows, columns].to_DM().det().as_expr())
        assert determinant.subs(dict(zip(parameters, (0, 2)))) != 0
        stripped = remove_boundary_factors(determinant, parameters)
        records.append({'seed': seed, 'rows': rows, 'columns': columns,
                        'determinant': str(determinant),
                        'after_removing_discriminant_units': str(stripped)})
        if stripped not in residual:
            residual.append(stripped)
        ideal = sp.groebner(residual+[1-z*delta], z, *parameters,
                            domain=sp.QQ, order='lex')
        if ideal.contains(sp.Integer(1)):
            report(f'rank {rank}, shape {matrix.shape}, {len(records)} minors cover D(Delta)')
            return {'shape_after_unit_row_operations': list(matrix.shape),
                    'rank_lower_bound': rank, 'minor_records': records,
                    'localized_ideal_is_unit': True}
    raise AssertionError(('minor charts do not cover', matrix.shape, rank, residual))


def cyclic_tensors(tensor):
    """All four candidates, checked below rather than assumed cyclic."""
    words = list(product(range(4), repeat=4))
    values = dict(zip(words, tensor))
    answer = []
    for position in range(4):
        answer.append({word: values[word[-position:]+word[:-position]]
                       if position else values[word] for word in words})
    return answer


def compute_certificate(report=lambda _: None):
    parameters, tensor = bivariate_tensor()
    u, t = parameters
    quadruples = list(product(range(4), repeat=4))
    triples = list(product(range(4), repeat=3))
    pairs = list(product(range(4), repeat=2))
    gram = sp.Matrix(16, 16, list(tensor))
    flip = [4*b+a for a, b in pairs]
    matrices = [gram, gram[flip, :], gram.T, gram.T[flip, :]]
    recorder = MultivariateFactorRecorder(parameters, (0, 2))
    frames, frame_witnesses = [], []
    for position, matrix in enumerate(matrices):
        relations, witness = relation_frame(matrix, recorder,
                                             f'dual source position {position}')
        frames.append(sp.Matrix([row for _, row in relations]).T)
        frame_witnesses.append(witness)
    assert recorder.certificate()['excluded_factors'] == ['3*t - 5']

    tensors = cyclic_tensors(tensor)
    cubic_frames = [sp.Matrix([[tensors[p][word+(h,) ] for h in range(4)]
                               for word in triples]) for p in range(4)]
    for frame in cubic_frames:
        assert all(frame[j, h] == 0 for j, word in enumerate(triples)
                   for h in range(4) if word[0]^word[1]^word[2] != h)
    membership = []
    for p in range(4):
        # Every three-tensor must lie in R_p V and V R_{p+1} over the
        # coefficient ring.  Fixed source-frame minors invert only 3t-5.
        for side in ('left', 'right'):
            q = p if side == 'left' else (p+1) % 4
            frame = frames[q]
            rows = frame_witnesses[q]['rows']
            inverse = frame[rows, :].to_DM().convert_to(recorder.field).inv()
            for h, letter in product(range(4), repeat=2):
                vector = sp.Matrix([cubic_frames[p][triples.index(
                    (a, b, letter) if side == 'left' else (letter, a, b)), h]
                                    for a, b in pairs])
                coefficients = (inverse*vector[rows, :].to_DM().convert_to(recorder.field)).to_Matrix()
                assert (frame*coefficients-vector).applyfunc(sp.cancel).is_zero_matrix
                for value in coefficients:
                    assert remove_boundary_factors(sp.denom(sp.cancel(value)), parameters) == 1
            membership.append({'position': p, 'side': side,
                               'all_four_contractions_in_relation_module': True})

    cubic_ranks = []
    quartic_ranks = []
    flattening_ranks = []
    for p in range(4):
        cubic_ranks.append(rank_cover(cubic_frames[p], 4, parameters, report))
        for color in range(4):
            words = [word for word in quadruples if word[0]^word[1]^word[2]^word[3] == color]
            left = sp.Matrix([[cubic_frames[p][triples.index(word[:3]), h]
                               if word[3] == h^color else 0 for h in range(4)]
                             for word in words])
            right = sp.Matrix([[cubic_frames[(p+1) % 4][triples.index(word[1:]), h]
                                if word[0] == h^color else 0 for h in range(4)]
                              for word in words])
            matrix = left.row_join(-right)
            rank = 7 if color == 0 else 8
            if color == 0:
                candidate = sp.Matrix([tensors[p][word] for word in words])
                assert left*sp.ones(4, 1) == candidate
                assert right*sp.ones(4, 1) == candidate
            record = rank_cover(matrix, rank, parameters, report)
            record.update({'position': p, 'color': color})
            quartic_ranks.append(record)
        for cut, rank in ((1, 4), (2, 6), (3, 4)):
            matrix = sp.Matrix(4**cut, 4**(4-cut), [tensors[p][word] for word in quadruples])
            record = rank_cover(matrix, rank, parameters, report)
            record.update({'position': p, 'cut': cut})
            flattening_ranks.append(record)

    return {'field': 'QQ(u,t)', 'open_factors': list(map(str, boundary_factors(parameters))),
            'source_frame_witnesses': frame_witnesses,
            'cubic_contraction_membership': membership,
            'cubic_frame_rank_witnesses': cubic_ranks,
            'quartic_intersection_witnesses': quartic_ranks,
            'quartic_flattening_witnesses': flattening_ranks,
            'rank_upper_bounds': 'Cubic frames have four columns; each quartic '
                'color-zero intersection matrix kills the constant vector '
                '(1,1,1,1,1,1,1,1). The other color matrices have eight columns. '
                'Every 2|2 flattening column belongs to the actual rank-six '
                'relation frame by the checked cubic contraction memberships.',
            'conditional_input': 'The independently computed cubic relation ranks '
               'give dim K3=4, so the four contractions span K3 on D(Delta).',
            'conclusion': 'Under that input, K4 is the displayed tensor line, '
               'K5=0 follows from its first flattening rank four, and the '
               'quadratic dual has dimensions 1,4,6,4,1,0 with all Frobenius '
               'pairings nondegenerate. No AS fiber is used as input.'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--certificate-json', type=Path)
    args = parser.parse_args()
    started = perf_counter()
    def report(message):
        print(f'{perf_counter()-started:.3f}s: {message}', flush=True)
    certificate = compute_certificate(report)
    canonical = json.dumps(certificate, sort_keys=True, separators=(',', ':'))
    if args.certificate_json:
        args.certificate_json.parent.mkdir(parents=True, exist_ok=True)
        args.certificate_json.write_text(json.dumps(certificate, indent=2, sort_keys=True)+'\n')
    print(json.dumps({'status': 'PASS', 'elapsed_seconds': round(perf_counter()-started, 3),
                      'certificate_sha256': hashlib.sha256(canonical.encode()).hexdigest()}, indent=2))


if __name__ == '__main__':
    main()
