#!/usr/bin/env python3
"""Exact positive and negative vertical boundaries of the Klein surface.

At u=28/25, 7/5, 10/3 the diagonal pencil is recovered from the
specialized quotient, rather than obtained by specializing a generic
choice of two basis rows.  In particular that generic basis loses rank
along u=28/25.  Every calculation below starts with the specialized raw
tensor over QQ(t), records actual nonzero minors and all denominators,
and checks full column/row identities.  A rational base point selects
pivots only; its AS regularity is not an input.

At u=7/5 and 10/3 the output is a sufficient principal AS open, by the
two-conic section-algebra and two-normal recognition theorems.  At
u=28/25 the good nodal quotient does not lift: a constant rank-two
evaluation point supplies a free-corner quotient and exponential growth
for EVERY t!=5/3.  The displayed normal families are not normal there.

as-decidability, 2026-12-11 / v0.22.
"""

import argparse
import hashlib
from itertools import combinations, product
import json
from pathlib import Path
from time import perf_counter

import sympy as sp

import klein_bivariate_inputs as inputs
from klein_normal_open_inputs import (
    FactorRecorder, compute_finite_inputs, nonzero_minor, relation_frame,
)
import verify_klein_bivariate_geometry as geometry
import verify_klein_normal_pencil as normal
import verify_indexed_klein_certificate as point


VERTICAL_VALUES = tuple(map(sp.Rational, ['28/25', '7/5', '10/3']))
OPEN_DATA = Path(__file__).parent/'data'/'klein-bivariate-boundary.json'


def negative_line_certificate():
    """A global polynomial frame and constant low-rank point on u=28/25."""
    (u, t), tensor = inputs.bivariate_tensor()
    value = sp.Rational(28, 25)
    tensor = tensor.subs(u, value)
    gram = sp.Matrix(16, 16, list(tensor))
    field = sp.QQ.frac_field(t)
    assert gram.to_DM().convert_to(field).rank() == 6
    addresses = [0, 5, 1, 4, 2, 3]
    determinant = sp.factor(gram[addresses, addresses].det())
    assert determinant == sp.Rational(3136, 625)*(3*t-5)**2
    assert all(sp.cancel(tensor[64*a+16*b+4*c+d]
                         -tensor[64*c+16*b+4*a+d]) == 0
               for a, b, c, d in product(range(4), repeat=4))

    # A frame valid on the whole input line, with no auxiliary denominators.
    colored_rows = [
        (0, [t, 5, 3*value, 14]), (0, [1, 3, 6, 25]),
        (1, [t, 1, 4, 5*value]), (1, [5, 3, 15, 21]),
        (2, [2*value, 10, 4, 14]), (3, [2, 3, 3, 5])]
    frame = sp.zeros(16, 6)
    for column, (color, coefficients) in enumerate(colored_rows):
        for a, coefficient in enumerate(coefficients):
            frame[4*a+(a ^ color), column] = coefficient
    frame_minor = sp.factor(frame[addresses, :].det())
    assert frame_minor == sp.Rational(112, 25)*(3*t-5)**2
    expansion = frame[addresses, :].inv()*gram[addresses, :]
    assert (frame*expansion-gram).applyfunc(sp.cancel).is_zero_matrix
    for coefficient in expansion:
        denominator = sp.Poly(sp.denom(sp.cancel(coefficient)), t, domain=sp.QQ)
        for factor, _ in sp.factor_list(denominator)[1]:
            assert factor.monic() == sp.Poly(t-sp.Rational(5, 3), t)

    root = sp.sqrt(210)
    algebraic = sp.QQ.algebraic_field(root)
    y = sp.Matrix([0, 0, 1, root/25])
    flip = [4*b+a for a, b in product(range(4), repeat=2)]
    first_odd_frame = frame[flip, :]
    evaluation = sp.Matrix.vstack(*[
        (sp.Matrix(4, 4, first_odd_frame.col(column)).T*y).T
        for column in range(6)])
    assert not any(entry.has(t) for entry in evaluation)
    assert evaluation.to_DM().convert_to(algebraic).rank() == 2
    assert evaluation[[0, 4], [0, 2]].det() == -sp.Rational(4704, 625)
    kernel = sp.Matrix([[-5*root/28, 0], [1, 0], [0, -root/6], [0, 1]])
    assert (evaluation*kernel).applyfunc(sp.simplify).is_zero_matrix
    assert kernel.to_DM().convert_to(algebraic).rank() == 2

    relations = point.relations_from_gram(gram)
    basis, image = point.paths(relations, 3)
    profile = [[sum(len(basis[p, degree, color]) for color in range(4))
                for degree in range(4)] for p in range(4)]
    assert profile == [[1, 4, 10, 22]]*4
    families = inputs.saturated_normal_families(value, t)
    intermediate = normal.add_quadratic_family(relations, families[0])
    bb, _ = point.paths(intermediate, 3)
    intermediate_profile = [[sum(len(bb[p, degree, color]) for color in range(4))
                             for degree in range(4)] for p in range(4)]
    assert intermediate_profile == [[1, 4, 9, 16]]*4
    # Explicitly disprove the normality identity which held after h was inverted.
    reduce_form = normal.reducer(basis, image)
    q = families[0]
    left = normal.word_product({(2,): sp.Integer(1)}, q[1])
    right = normal.word_product(q[0], {(2,): sp.Integer(1)})
    defect = reduce_form(0, left)-reduce_form(0, right)
    assert not defect.is_zero_matrix
    return {
        'parameter_line': 'u=28/25, 3*t-5 != 0',
        'field_for_rank_two_point': 'QQ(sqrt(210))',
        'flattening_rank': 6, 'rank_six_minor_addresses': addresses,
        'rank_six_minor': str(determinant), 'even_position_swap_verified': True,
        'global_relation_frame_by_color':
            [[color, [str(entry) for entry in row]] for color, row in colored_rows],
        'global_relation_frame_minor': str(frame_minor),
        'all_raw_columns_expanded_in_frame': True,
        'frame_identification_only_parameter_denominator': '3*t-5',
        'rank_two_relation_position': 1, 'point': [str(entry) for entry in y],
        'evaluation_matrix': [[str(entry) for entry in row]
                              for row in evaluation.tolist()],
        'evaluation_rank': 2, 'constant_rank_two_minor': '-4704/625',
        'kernel_columns': [[str(entry) for entry in row] for row in kernel.tolist()],
        'free_corner_generator_lower_bound': 4, 'free_corner_generator_degree': 4,
        'generic_ambient_dimensions_through_three': profile,
        'generic_one_quotient_dimensions_through_three': intermediate_profile,
        'failed_normality_identity': 'letter 2 at position 0 times q0[1] = q0[0] times letter 2 at position 2',
        'nonzero_generic_reduced_normality_defect': [str(entry) for entry in defect],
        'scope': 'The global frame, constant rank-two point, rank-six minor and '
                 'even-position symmetry satisfy the free-corner lemma for every '
                 'complex t!=5/3. Hence exponential growth and failure of AS '
                 'regularity hold on the entire line. The displayed quadratic '
                 'families are not normal on this line; the good nodal quotient '
                 'geometry alone is insufficient for positive recognition.'}


def primitive_pencil(pencil, parameter):
    """Clear rational numeric contents as well as parameter denominators."""
    z = sp.Dummy('z')
    rows = []
    for row in pencil:
        polynomial = sp.Poly(sum(value*z**j for j, value in enumerate(row)),
                             parameter, z, domain=sp.QQ)
        _, integral = polynomial.clear_denoms(convert=True)
        _, primitive = integral.primitive()
        if primitive.LC() < 0:
            primitive = -primitive
        expression = primitive.as_expr()
        rows.append([sp.factor(expression.coeff(z, j)) for j in range(4)])
    return rows


def line_geometry(tensor, families, recorder, report=lambda _: None):
    """All eight actual graph projections and four fresh nodal pencils."""
    parameter = recorder.parameter
    parameters = (parameter,)
    gram = sp.Matrix(16, 16, list(tensor))
    flip = [4*b+a for a, b in product(range(4), repeat=2)]
    matrices = [gram, gram[flip, :], gram.T, gram.T[flip, :]]
    relations, source_witnesses = [], []
    for position, matrix in enumerate(matrices):
        component, witness = relation_frame(
            matrix, recorder, f'boundary original relation frame {position}')
        relations.append(component)
        source_witnesses.append(witness)
    for selected in families:
        relations = normal.add_quadratic_family(relations, selected)
    relations = geometry.polynomial_relation_rows(relations, parameters, recorder)
    normal.assert_relation_ranks_and_colors(relations, 8)
    for position in range(4):
        nonzero_minor(sp.Matrix([r for _, r in relations[position]]), 8,
                      recorder, f'boundary quotient relation frame {position}')

    quartics, cubics = {}, {}
    for position, side in product(range(4), range(2)):
        data = geometry.evaluation_data(relations[position], parameters, side)
        quartics[position, side] = geometry.minor_coefficients(data, 4, parameters)
        cubics[position, side] = geometry.minor_coefficients(data, 3, parameters)
    pencils, pencil_records = [], []
    for position in range(4):
        pencil = primitive_pencil(
            geometry.diagonal_quadrics(quartics[position, 0], parameters), parameter)
        matrix = sp.Matrix(pencil)
        assert matrix.to_DM().convert_to(recorder.field).rank() == 2
        minors = []
        for pair in combinations(range(4), 2):
            determinant = sp.factor(matrix[:, list(pair)].det())
            minors.append({'columns': list(pair), 'determinant': str(determinant)})
            if determinant != 0:
                recorder.add_nonzero(determinant,
                                     f'boundary nodal pencil {position}/{pair}')
        zero_pairs = [entry['columns'] for entry in minors
                      if sp.sympify(entry['determinant']) == 0]
        assert len(zero_pairs) == 1
        # Exactly one zero minor and the other five nonzero imply that no
        # coefficient column vanishes; this also holds on the recorded open.
        assert all(matrix[:, j] != sp.zeros(2, 1) for j in range(4))
        pencils.append(pencil)
        pencil_records.append({
            'position': position,
            'quadric_diagonal_coefficients': [[str(v) for v in row] for row in pencil],
            'all_six_pencil_minors': minors,
            'unique_proportional_column_pair': zero_pairs[0],
            'curve_type': 'two smooth conics meeting transversely at two points',
            'hyperplane_multidegree': [2, 2]})
    report('four saturated pencils recovered; one vanishing Plucker pair each')

    projections = []
    for position, side in product(range(4), range(2)):
        curve = (position+side) % 4
        comparison = geometry.quadratic_ideal_degree_four(pencils[curve])
        quartic = quartics[position, side]
        cubic = cubics[position, side]
        assert geometry.color_rank_and_nullspace(quartic, 4, parameters, False)[0] == 19
        assert geometry.color_rank_and_nullspace(comparison, 4, parameters, False)[0] == 19
        assert geometry.color_rank_and_nullspace(
            quartic.col_join(comparison), 4, parameters, False)[0] == 19
        quartic_witness = nonzero_minor(
            quartic, 19, recorder, f'boundary quartic graph span {position}/{side}')
        cubic_witness = nonzero_minor(
            cubic, 20, recorder, f'boundary cubic graph span {position}/{side}')
        projections.append({'position': position, 'side': side, 'curve': curve,
                            'quartic_witness': quartic_witness,
                            'cubic_witness': cubic_witness,
                            'generic_joined_quartic_rank': 19})
        report(f'boundary graph {position}/{side}: ranks 19 and 20 certified')
    return {'original_relation_identification_charts': source_witnesses,
            'pencils': pencil_records,
            'all_eight_projections': projections,
            'cocycle': 'mu(a,b)=(-1)^((a&1)*(b>>1))',
            'scope': 'On the recorded open all four quotient curves have two smooth '
                     'conics and all eight projections are isomorphism graphs. '
                     'The nodal section-algebra theorem supplies full Koszulity.'}


def certificate_on_line(value, report=lambda _: None, *, base_point=2,
                        ordering='natural', component='all'):
    value = sp.Rational(value)
    assert value in VERTICAL_VALUES
    (u, t), tensor = inputs.bivariate_tensor()
    tensor = tensor.subs(u, value)
    families = inputs.saturated_normal_families(value, t)
    recorder = FactorRecorder(t, base_point=base_point, ordering=ordering)
    result = {'field': 'QQ(t)', 'u': str(value),
              'base_point': str(recorder.base_point), 'ordering': ordering,
              'normal_type': 'saturated'}
    if component in ('all', 'geometry'):
        result['geometry'] = line_geometry(tensor, families, recorder, report)
    if component in ('all', 'finite') and value != sp.Rational(28, 25):
        result['finite'] = compute_finite_inputs(
            tensor, families, recorder, report, injection_mode='dimensions')
    if value == sp.Rational(28, 25):
        if component in ('all', 'finite'):
            result['obstruction'] = negative_line_certificate()
            report('u=28/25: whole-line rank-two free-corner obstruction certified')
        result['quotient_geometry_open'] = recorder.certificate()
        result['scope'] = ('The ambient algebra has exponential growth on the whole '
                           'input line; its displayed quotient is nodal on the '
                           'separately recorded geometric open. No AS recognition '
                           'is claimed on this line.' if component != 'geometry' else
                           'Only the quotient nodal-geometry certificate is computed; '
                           'no ambient AS recognition is asserted.')
        return result
    result['recognition_open'] = recorder.certificate()
    result['scope'] = (
        'Sufficient AS-recognition open on the specified line, by independently '
        'certified nodal quotient geometry and finite two-normal inputs. '
        'No complete line AS-locus or assertion about excluded points.'
        if component == 'all' else
        'Only the selected certificate component; no standalone AS conclusion.')
    return result


def compact_boundary_data(certificate):
    """Public formulas extracted only after the full exact computations."""
    assert certificate['component'] == 'all'
    records = {row['u']: row for row in certificate['lines']}
    assert set(records) == set(map(str, VERTICAL_VALUES))
    nodal_products = {
        '28/25': '(3*t - 5)*(3*t - 4)*(25*t - 14)*(125*t - 56)',
        '7/5': '(3*t - 5)*(3*t - 4)*(25*t - 14)*(10*t - 7)',
        '10/3': '(3*t - 5)*(3*t - 4)*(25*t - 14)*(63*t - 250)'}
    positive = []
    for value in ('7/5', '10/3'):
        row = records[value]
        opened = row['recognition_open']
        assert sp.Rational(opened['product_at_two']) != 0
        positive.append({
            'u': value, 'base_t': '2',
            'excluded_factors': opened['excluded_factors'],
            'factor_count': len(opened['excluded_factors']),
            'product_degree': opened['product_degree'],
            'product_at_two_nonzero': True,
            'nodal_pencil_product': nodal_products[value],
            'diagonal_quadric_coefficients':
                [entry['quadric_diagonal_coefficients'] for entry in row['geometry']['pencils']],
            'scope': 'Sufficient principal AS open on this line; excluded points '
                     'are not asserted to be non-AS.'})
    negative = records['28/25']
    return {
        'version': 'v0.22', 'positive_lines': positive,
        'negative_line': {
            'u': '28/25', 'input_domain': '3*t-5 != 0',
            'rank_two_point': negative['obstruction']['point'],
            'scope': 'Every input fiber has exponential growth by a free-corner quotient.'},
        'nodal_quotient_on_negative_line': {
            'nodal_pencil_product': nodal_products['28/25'],
            'sufficient_geometry_open_factors':
                negative['quotient_geometry_open']['excluded_factors'],
            'diagonal_quadric_coefficients':
                [entry['quadric_diagonal_coefficients']
                 for entry in negative['geometry']['pencils']],
            'scope': 'The good quotient does not lift: the displayed quadratic '
                     'normal-family identity fails on the ambient negative line.'}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--u', choices=['28/25', '7/5', '10/3'])
    parser.add_argument('--base-t', default='2')
    parser.add_argument('--pivot-ordering', default='natural')
    parser.add_argument('--component', choices=['all', 'geometry', 'finite'], default='all')
    parser.add_argument('--certificate-json', type=Path)
    parser.add_argument('--write-open-data', action='store_true')
    args = parser.parse_args()
    started = perf_counter()

    def report(message):
        print(f'{perf_counter()-started:.3f}s: {message}', flush=True)

    values = [sp.Rational(args.u)] if args.u else VERTICAL_VALUES
    certificates = [certificate_on_line(
        value, report, base_point=sp.Rational(args.base_t),
        ordering=args.pivot_ordering, component=args.component) for value in values]
    certificate = {'mode': 'two positive vertical boundaries and one exponential-growth line',
                   'component': args.component, 'lines': certificates}
    primary = (not args.u and args.component == 'all'
               and sp.Rational(args.base_t) == 2 and args.pivot_ordering == 'natural')
    if args.write_open_data:
        assert primary, 'the compact formula list belongs to the default full run'
        OPEN_DATA.write_text(json.dumps(compact_boundary_data(certificate),
                                       indent=2, sort_keys=True)+'\n')
    if primary:
        assert json.loads(OPEN_DATA.read_text()) == compact_boundary_data(certificate)
    canonical = json.dumps(certificate, sort_keys=True, separators=(',', ':'))
    digest = hashlib.sha256(canonical.encode()).hexdigest()
    if args.certificate_json:
        args.certificate_json.parent.mkdir(parents=True, exist_ok=True)
        args.certificate_json.write_text(json.dumps(certificate, indent=2, sort_keys=True)+'\n')
    print(json.dumps({'status': 'PASS', 'elapsed_seconds': round(perf_counter()-started, 3),
                      'certificate_sha256': digest, 'component': args.component,
                      'opens': [{'u': row['u'], 'open': row.get('recognition_open', row.get('quotient_geometry_open'))}
                                for row in certificates]}, indent=2))


if __name__ == '__main__':
    main()
