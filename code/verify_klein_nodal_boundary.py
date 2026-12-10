#!/usr/bin/env python3
"""Independent elliptic/normal certificates at the same-completion boundary.

The five parameters 1/2, 4/3, 2/5, 25/21, 14/25 have quotient curves made
of two smooth conics meeting transversely at two points.  The additional
parameter c=123/196 has smooth elliptic quotient curves.  Every calculation
starts with the original tensor specialized over QQ; no generic chart,
previously known AS fiber, cache or all-degree Hilbert series is an input.

The finite certificate consists of A/B/C through degree four, the dual
through degree five, all low normal injections, and all eight graph
projections.  The paper's nodal section-algebra theorem and two-normal
recognition theorem supply the all-degree AS conclusion.

as-decidability, 2026-12-10 / v0.20.
"""

import argparse
import hashlib
from itertools import combinations, product
import json
from pathlib import Path
from time import perf_counter

import sympy as sp

import verify_indexed_klein_certificate as point
import verify_klein_center_obstruction as obstruction
import verify_klein_elliptic_open as geometric
import verify_klein_euler_derivations as euler
import verify_klein_normal_pencil as normal


NODAL_PARAMETERS = tuple(map(sp.Rational,
                            ['1/2', '4/3', '2/5', '25/21', '14/25']))
SMOOTH_PARAMETER = sp.Rational(123, 196)


def dimensions(basis, maximum):
    return [[sum(len(basis[p, degree, color]) for color in range(4))
             for degree in range(maximum+1)] for p in range(4)]


def check_normal_identities(relations, basis, image, families):
    """Check the actual specialized relations, not a generic row reduction."""
    normal.verify_shift(relations)
    reduce_form = normal.reducer(basis, image)
    for selected in families:
        for p in range(4):
            shifted = {(a ^ (p % 2), b ^ ((p+1) % 2)): coefficient
                       for (a, b), coefficient in selected[p].items()}
            assert (reduce_form((p+2) % 4, shifted)
                    == reduce_form((p+2) % 4, selected[(p+2) % 4]))
            for a in range(4):
                left = normal.word_product(
                    {(a,): sp.Integer(1)}, selected[(p+1) % 4])
                right = normal.word_product(
                    selected[p], {(a ^ (p % 2),): sp.Integer(1)})
                assert reduce_form(p, left) == reduce_form(p, right)
    for p in range(4):
        assert (reduce_form(p, normal.word_product(families[0][p], families[1][(p+2) % 4]))
                == reduce_form(p, normal.word_product(families[1][p], families[0][(p+2) % 4])))


def geometric_certificate(quotient, parameter, nodal):
    """Fresh pencils and the full graph schemes in both projection directions."""
    quartics, cubics = {}, {}
    for position, side in product(range(4), range(2)):
        data = geometric.evaluation_data(quotient[position], parameter, side)
        quartics[position, side] = geometric.minor_coefficients(data, 4, parameter)
        cubics[position, side] = geometric.minor_coefficients(data, 3, parameter)

    pencils, pencil_records = [], []
    for position in range(4):
        # A generic pencil basis can become dependent (notably at t=2/5).
        # Recover the two quadrics from this fiber's actual quartic minor span.
        assert quartics[position, 0].to_DM().rank() == 19
        pencil = geometric.diagonal_quadrics(quartics[position, 0], parameter)
        matrix = sp.Matrix(pencil)
        assert matrix.shape == (2, 4) and matrix.to_DM().rank() == 2
        assert all(value.is_Rational for value in matrix)
        minors = [{'columns': list(pair),
                   'determinant': str(matrix[:, list(pair)].det())}
                  for pair in combinations(range(4), 2)]
        zero_pairs = [row['columns'] for row in minors if sp.Rational(row['determinant']) == 0]
        assert len(zero_pairs) == (1 if nodal else 0)
        assert all(matrix[:, j] != sp.zeros(2, 1) for j in range(4))
        pencils.append(pencil)
        pencil_records.append({
            'position': position,
            'quadric_diagonal_coefficients': [[str(v) for v in row] for row in pencil],
            'all_six_pencil_minors': minors,
            'unique_proportional_column_pair': zero_pairs[0] if nodal else None,
            'curve_type': ('two smooth conics meeting transversely at two points'
                           if nodal else 'smooth genus-one complete intersection'),
            'hyperplane_multidegree': [2, 2] if nodal else [4]})

    projections = []
    for position, side in product(range(4), range(2)):
        curve = (position+side) % 4
        comparison = geometric.quadratic_ideal_degree_four(pencils[curve])
        quartic = quartics[position, side]
        cubic = cubics[position, side]
        ranks = {'quartic_minors': quartic.to_DM().rank(),
                 'cubic_minors': cubic.to_DM().rank(),
                 'quadric_ideal_degree_four': comparison.to_DM().rank(),
                 'joined_quartic_span': quartic.col_join(comparison).to_DM().rank()}
        assert ranks == {'quartic_minors': 19, 'cubic_minors': 20,
                         'quadric_ideal_degree_four': 19, 'joined_quartic_span': 19}
        projections.append({
            'position': position, 'side': side, 'curve': curve,
            'ranks': ranks,
            'quartic_matrix_sha256': euler.matrix_digest(quartic),
            'cubic_matrix_sha256': euler.matrix_digest(cubic)})
    return {'pencils': pencil_records, 'all_eight_projections': projections,
            'cocycle': 'mu(a,b)=(-1)^((a&1)*(b>>1))',
            'scope': 'Rank-three kernel lines over the complete-intersection schemes '
                     'give all four isomorphism graphs. The section-algebra theorem '
                     'identifies the entire quadratic quotient.'}


def certificate_at(value, report=lambda _: None):
    parameter, tensor = obstruction.same_completion_curve()
    gram = sp.Matrix(16, 16, list(tensor)).subs(parameter, value)
    assert all(entry.is_Rational for entry in gram)
    relations = point.relations_from_gram(gram)
    families = normal.normal_families(value)
    intermediate = normal.add_quadratic_family(relations, families[0])
    quotient = normal.add_quadratic_family(intermediate, families[1])
    for current, rank in ((relations, 6), (intermediate, 7), (quotient, 8)):
        normal.assert_relation_ranks_and_colors(current, rank)

    ab, ai = point.paths(relations, 4)
    bb, bi = point.paths(intermediate, 4)
    cb, _ = point.paths(quotient, 4)
    path_dimensions = {'A': dimensions(ab, 4), 'B=A/(q0)': dimensions(bb, 4),
                       'C=A/(q0,q1)': dimensions(cb, 4)}
    assert path_dimensions == {'A': [[1, 4, 10, 20, 35]]*4,
                               'B=A/(q0)': [[1, 4, 9, 16, 25]]*4,
                               'C=A/(q0,q1)': [[1, 4, 8, 12, 16]]*4}
    check_normal_identities(relations, ab, ai, families)
    injections = normal.low_multiplication_certificate(ab, ai, families[0], 'A, q0')
    injections += normal.low_multiplication_certificate(bb, bi, families[1], 'B, q1')
    assert len(injections) == 144

    dual = normal.arbitrary_quadratic_dual(relations)
    eb, ei = point.paths(dual, 5)
    dual_dimensions = dimensions(eb, 5)
    assert dual_dimensions == [[1, 4, 6, 4, 1, 0]]*4
    frobenius = point.frobenius_ranks(eb, ei)
    assert frobenius == [[1, 4, 6, 4, 1]]*4
    report(f't={value}: true relation ranks, normality, 144 injections and 20 Frobenius pairings')

    nodal = value in NODAL_PARAMETERS
    assert nodal or value == SMOOTH_PARAMETER
    geometry = geometric_certificate(quotient, parameter, nodal)
    report(f't={value}: all eight graphs; '+('two-conic curves' if nodal else 'smooth curves'))
    return {'parameter': str(value), 'field': 'QQ',
            'relation_ranks_by_stage': [[6]*4, [7]*4, [8]*4],
            'normality_shift_invariance_and_commutation': True,
            'finite_path_dimensions_through_four': path_dimensions,
            'low_injections': injections,
            'dual_dimensions_through_five': dual_dimensions,
            'dual_frobenius_pairing_ranks': frobenius,
            'geometry': geometry}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--certificate-json', type=Path)
    args = parser.parse_args()
    started = perf_counter()
    def report(message):
        print(f'{perf_counter()-started:.3f}s: {message}', flush=True)
    records = [certificate_at(value, report)
               for value in NODAL_PARAMETERS+(SMOOTH_PARAMETER,)]
    certificate = {
        'curve': 'same completion S_prime=S', 'fibers': records,
        'ambient_degree_cutoff': 4, 'dual_degree_cutoff': 5,
        'scope': 'Independent finite certificates for the five nodal parameters and c. '
                 'No previous AS recognition at c is used. All-degree AS regularity '
                 'follows from the section-algebra and two-normal recognition theorems; '
                 'their proofs are not formally checked by this script.'}
    canonical = json.dumps(certificate, sort_keys=True, separators=(',', ':'))
    digest = hashlib.sha256(canonical.encode()).hexdigest()
    if args.certificate_json:
        args.certificate_json.parent.mkdir(parents=True, exist_ok=True)
        args.certificate_json.write_text(json.dumps(certificate, indent=2, sort_keys=True)+'\n')
    print(json.dumps({'status': 'PASS', 'elapsed_seconds': round(perf_counter()-started, 3),
                      'parameters': [str(v) for v in NODAL_PARAMETERS+(SMOOTH_PARAMETER,)],
                      'nodal_fibers': 5, 'smooth_fibers': 1,
                      'certificate_sha256': digest}, indent=2))


if __name__ == '__main__':
    main()
