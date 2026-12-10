#!/usr/bin/env python3
"""Exact finite inputs and quotient graphs at the nine boundary intersections.

Every input is reconstructed from the original two-variable tensor and then
specialized over QQ.  Four vertical points have four-line-cycle or
double-conic quotients.  The origin has a concurrent-four-line quotient.
The remaining four points fail half the quotient-graph tests and receive no
positive recognition conclusion here.  All-degree Koszulity of a positive
quotient is a separate geometric theorem, not inferred from finite profiles.

as-decidability, 2026-12-11 / v0.23.
"""

import argparse
import hashlib
from itertools import combinations, product
import json
from pathlib import Path
from time import perf_counter

import sympy as sp

import klein_bivariate_inputs as inputs
import verify_indexed_klein_certificate as point
import verify_klein_bivariate_geometry as geometry
import verify_klein_normal_pencil as normal
from verify_klein_bivariate_boundary import primitive_pencil


POINTS = (
    ('7/5', '4/3', 'four-line cycle'),
    ('7/5', '14/25', 'double conic'),
    ('7/5', '7/10', 'odd graph failure'),
    ('10/3', '4/3', 'double conic'),
    ('10/3', '14/25', 'four-line cycle'),
    ('10/3', '250/63', 'odd graph failure'),
    ('0', '0', 'four concurrent lines'),
    ('294/625', '14/25', 'even graph failure'),
    ('8/3', '4/3', 'even graph failure'),
)


def profile(basis, maximum):
    return [[sum(len(basis[p, n, h]) for h in range(4))
             for n in range(maximum+1)] for p in range(4)]


def rank_witness(matrix):
    """Rational rank with an actual nonzero maximal minor."""
    domain = matrix.to_DM().convert_to(sp.QQ)
    columns = list(domain.rref()[1])
    rows = list(domain.extract(list(range(matrix.rows)), columns).transpose().rref()[1])
    assert len(rows) == len(columns) == domain.rank()
    determinant = sp.QQ.to_sympy(domain.extract(rows, columns).det())
    assert determinant != 0
    return {'rank': len(rows), 'rows': rows, 'columns': columns,
            'determinant': str(determinant)}


def pencil_type(pencil):
    """Classify the projective coefficient columns of a diagonal pencil."""
    matrix = sp.Matrix(pencil)
    assert matrix.rank() == 2
    zero = [j for j in range(4) if matrix[:, j].is_zero_matrix]
    remaining = [j for j in range(4) if j not in zero]
    groups = []
    while remaining:
        j = remaining.pop(0)
        group = [j]+[k for k in remaining if matrix[:, [j, k]].det() == 0]
        remaining = [k for k in remaining if k not in group]
        groups.append(group)
    sizes = sorted(map(len, groups))
    if not zero and sizes == [2, 2]:
        kind = 'four-line cycle'
    elif not zero and sizes == [1, 3]:
        kind = 'double conic'
    elif len(zero) == 1 and sizes == [1, 1, 1]:
        kind = 'four concurrent lines'
    else:
        raise AssertionError(('unexpected diagonal pencil type', zero, groups, pencil))
    return {'curve_type': kind, 'zero_columns': zero,
            'proportional_nonzero_column_classes': groups,
            'all_six_pencil_minors': [
                {'columns': list(pair),
                 'determinant': str(sp.factor(matrix[:, list(pair)].det()))}
                for pair in combinations(range(4), 2)]}


def point_certificate(u_value, t_value, expected_type, report=lambda _: None):
    u_value, t_value = map(sp.Rational, (u_value, t_value))
    assert 3*t_value-5 != 0
    (u, t), tensor = inputs.bivariate_tensor()
    tensor = tensor.subs({u: u_value, t: t_value})
    assert all(value.is_Rational for value in tensor)
    gram = sp.Matrix(16, 16, list(tensor))
    relations = point.relations_from_gram(gram)
    normal.assert_relation_ranks_and_colors(relations, 6)
    normal.verify_shift(relations)
    families = inputs.saturated_normal_families(u_value, t_value)

    ab, ai = point.paths(relations, 4)
    a_profile = profile(ab, 4)
    assert a_profile == [[1, 4, 10, 20, 35]]*4
    reduce_form = normal.reducer(ab, ai)
    for family in families:
        for p in range(4):
            shifted = {(a ^ (p % 2), b ^ ((p+1) % 2)): value
                       for (a, b), value in family[p].items()}
            assert reduce_form((p+2) % 4, shifted) == reduce_form(
                (p+2) % 4, family[(p+2) % 4])
            for a in range(4):
                assert reduce_form(p, normal.word_product(
                    {(a,): sp.Integer(1)}, family[(p+1) % 4])) == reduce_form(
                    p, normal.word_product(family[p],
                                          {(a ^ (p % 2),): sp.Integer(1)}))
    for p in range(4):
        assert reduce_form(p, normal.word_product(families[0][p], families[1][(p+2) % 4])) == reduce_form(
            p, normal.word_product(families[1][p], families[0][(p+2) % 4]))
    intermediate = normal.add_quadratic_family(relations, families[0])
    bb, _ = point.paths(intermediate, 4)
    assert profile(bb, 4) == [[1, 4, 9, 16, 25]]*4
    quotient = normal.add_quadratic_family(intermediate, families[1])
    normal.assert_relation_ranks_and_colors(quotient, 8)
    cb, _ = point.paths(quotient, 4)
    dual = point.quadratic_dual(relations)
    eb, ei = point.paths(dual, 5)
    e_profile = profile(eb, 5)
    assert e_profile == [[1, 4, 6, 4, 1, 0]]*4
    pairings = point.frobenius_ranks(eb, ei)
    report(f'({u_value},{t_value}): finite normal, dual and pairing inputs pass')

    # The dummy variable is required by the polynomial utility API, but all
    # actual coefficients are rational constants and all ranks are over QQ.
    dummy = sp.Symbol('unused_parameter')
    quartics, projections, pencils = {}, [], {}
    for p, side in product(range(4), range(2)):
        data = geometry.evaluation_data(quotient[p], (dummy,), side)
        quartic = geometry.minor_coefficients(data, 4, (dummy,))
        cubic = geometry.minor_coefficients(data, 3, (dummy,))
        assert not any(value.has(dummy) for value in quartic)
        assert not any(value.has(dummy) for value in cubic)
        qw, cw = rank_witness(quartic), rank_witness(cubic)
        curve = (p+side) % 4
        failed_parity = {'even graph failure': 0, 'odd graph failure': 1}.get(expected_type)
        expected_rank = (17, 18) if failed_parity is not None and curve % 2 == failed_parity else (19, 20)
        assert (qw['rank'], cw['rank']) == expected_rank, (u_value, t_value, p, side, qw['rank'], cw['rank'])
        quartics[p, side] = quartic
        projections.append({'position': p, 'side': side, 'target_curve': curve,
                            'quartic_rank_witness': qw, 'cubic_rank_witness': cw})
        if side == 0 and qw['rank'] == 19:
            pencil = primitive_pencil(geometry.diagonal_quadrics(quartic, (dummy,)), dummy)
            record = {'position': p,
                      'diagonal_quadric_coefficients': [[str(x) for x in row] for row in pencil]}
            if not expected_type.endswith('graph failure'):
                record.update(pencil_type(pencil))
                assert record['curve_type'] == expected_type
            pencils[p] = (pencil, record)

    for record in projections:
        curve = record['target_curve']
        if curve not in pencils:
            record['graph_certified'] = False
            continue
        pencil, _ = pencils[curve]
        comparison = geometry.quadratic_ideal_degree_four(pencil)
        assert comparison.to_DM().convert_to(sp.QQ).rank() == 19
        joined = quartics[record['position'], record['side']].col_join(comparison)
        assert joined.to_DM().convert_to(sp.QQ).rank() == 19
        record['joined_quartic_rank'] = 19
        record['graph_certified'] = True
    graph_count = sum(record['graph_certified'] for record in projections)
    assert graph_count == (4 if expected_type.endswith('graph failure') else 8)
    if graph_count == 8:
        assert profile(cb, 4) == [[1, 4, 8, 12, 16]]*4
    else:
        failed_parity = {'even graph failure': 0, 'odd graph failure': 1}[expected_type]
        assert profile(cb, 4) == [[1, 4, 8, 12 if p % 2 == failed_parity else 14, 22]
                                  for p in range(4)]
    report(f'({u_value},{t_value}): {expected_type}, {graph_count} graph projections certified')
    return {
        'field': 'QQ', 'u': str(u_value), 't': str(t_value),
        'input_relation_ranks': [6]*4,
        'ambient_dimensions_through_four': a_profile,
        'one_quotient_dimensions_through_four': profile(bb, 4),
        'two_quotient_dimensions_through_four': profile(cb, 4),
        'dual_dimensions_through_five': e_profile,
        'all_twenty_frobenius_pairing_ranks': pairings,
        'normality_shift_invariance_commutation_checked': True,
        'quadratic_normal_families': [[normal.encode_form(component) for component in family]
                                       for family in families],
        'quotient_relation_frames': [[{'color': color, 'coefficients': list(map(str, row))}
                                       for color, row in part] for part in quotient],
        'recovered_pencils': [record for _, record in pencils.values()],
        'graph_projections': projections, 'complete_graph_certificate': graph_count == 8,
        'geometric_type': expected_type,
        'scope': ('The finite normal-extension inputs and all eight scheme graph '
                  'projections are certified. All-degree quotient Koszulity requires '
                  'the separate theorem for the recorded curve type.' if graph_count == 8 else
                  'Finite normality and Frobenius inputs hold, but four '
                  'projections fail the quartic graph criterion. No positive '
                  'recognition follows from this certificate.')}


def compute_certificate(report=lambda _: None):
    return {'mode': 'nine rational boundary intersections',
            'points': [point_certificate(u, t, kind, report) for u, t, kind in POINTS],
            'scope': 'Exact finite algebra and graph geometry only; all-degree positive '
                     'or negative conclusions are stated and proved separately.'}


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
