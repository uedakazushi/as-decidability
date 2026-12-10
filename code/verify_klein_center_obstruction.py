#!/usr/bin/env python3
"""A first-order quartic-center obstruction at the period-two Klein point.

as-decidability, 2026-12-10 / v0.17.

All arithmetic in this verifier is over QQ or QQ(t).  It reconstructs the
same-completion curve directly from the maintained tensor formula, checks
its cyclic rank-six identities, and evaluates its tangent at c=123/196.

At c the full candidate tangent has dimension 77 and the GL(4)^4 orbit
has dimension 61.  The explicit curve has a rank-two first-order map
Z(B_c)_4 -> coker(delta_4), with a three-dimensional kernel.  Thus at
most three independent quartic centers can extend over the full
candidate scheme near c.  In particular four quartic central parameters
cannot extend there.

No build cache, external repository, finite-field rank, or other
verifier's generated certificate is an input.  The independently known
AS property at c is used in the paper, not proved again by this script.
The rank-one image of the FULL tangent obstruction map follows in the
paper from the alternating-evaluation-kernel calculation together with
this nonzero example; it is not directly computed here.
"""

import argparse
from functools import cache, reduce
import hashlib
from itertools import product
import json
from math import comb
from operator import xor
from pathlib import Path
from time import perf_counter

import sympy as sp

import verify_indexed_klein_certificate as point
import verify_klein_euler_derivations as euler
import verify_klein_family as family
import verify_klein_tangent_space as tangent


PARAMETER = sp.Rational(123, 196)


def multiply(left, right):
    return (left.to_DM()*right.to_DM()).to_Matrix()


def same_completion_curve():
    """The same two-by-two matrix is used for both thick blocks."""
    parameter = sp.Symbol('t')
    u = sp.Matrix([[1, 2], [3, 5]])
    v = sp.Matrix([[2, 3], [5, 7]])
    matrix = sp.Matrix([[parameter, 1], [5, 3]])
    x, y = point.cross_blocks(u, v)
    thick = matrix.row_join(x).col_join(y.row_join(y*matrix.inv()*x))
    blocks = [thick, thick.T]

    def thin(i, j):
        return u[i, j-2] if i < 2 else v[i-2, j]

    def value(i, j, k, ell):
        if i ^ j ^ k ^ ell:
            return sp.Integer(0)
        h = i ^ j
        return sp.cancel(blocks[h][i, k] if h < 2
                         else thin(i, j)*thin(k, ell ^ 1))

    vector = sp.Matrix([value(*word) for word in tangent.WORDS])
    return parameter, vector


def candidate_at_c(report):
    """All exact tangent spaces and relation frames, with no symmetry restriction."""
    gram, relations, _ = family.family_input(PARAMETER)
    tensor = sp.Matrix(list(gram))
    blocks = [tangent.rank_tangent_block(tensor, p)[0] for p in (0, 1)]
    constraints = sp.Matrix.vstack(*blocks)
    assert constraints.shape == (200, 256)
    assert constraints.to_DM().rank() == 179
    orbit = tangent.orbit_directions(tensor)
    assert (constraints*orbit).is_zero_matrix
    orbit_pivots = list(orbit.to_DM().rref()[1])
    orbit_basis = orbit[:, orbit_pivots]
    assert orbit_basis.cols == 61

    pieces, representatives, records = [], [], []
    for h in range(4):
        addresses = [j for j, word in enumerate(tangent.WORDS)
                     if tangent.color(word) == h]
        local = constraints[:, addresses]
        kernel = tangent.normalized_kernel(local)
        local_orbit = orbit[addresses, :]
        pivots = list(local_orbit.to_DM().rref()[1])
        orbit_part = local_orbit[:, pivots]
        joint_pivots = list(orbit_part.row_join(kernel).to_DM().rref()[1])
        chosen = [j-orbit_part.cols for j in joint_pivots if j >= orbit_part.cols]
        quotient = kernel[:, chosen]
        full_kernel = sp.zeros(256, kernel.cols)
        full_quotient = sp.zeros(256, quotient.cols)
        for j, address in enumerate(addresses):
            full_kernel[address, :] = kernel[j, :]
            full_quotient[address, :] = quotient[j, :]
        pieces.append(full_kernel)
        representatives.append(full_quotient)
        records.append({
            'color': h, 'tangent_dimension': kernel.cols,
            'orbit_dimension': orbit_part.cols,
            'quotient_dimension': quotient.cols,
            'selected_kernel_columns': chosen})
    full_tangent = sp.Matrix.hstack(*pieces)
    quotient = sp.Matrix.hstack(*representatives)
    assert full_tangent.shape == (256, 77)
    assert quotient.shape == (256, 16)
    assert [row['tangent_dimension'] for row in records] == [19, 18, 20, 20]
    assert [row['orbit_dimension'] for row in records] == [13, 16, 16, 16]
    assert [row['quotient_dimension'] for row in records] == [6, 2, 4, 4]
    assert (constraints*full_tangent).is_zero_matrix
    assert (constraints*quotient).is_zero_matrix
    assert orbit_basis.row_join(quotient).to_DM().rank() == 77

    frames, columns = [], []
    for p in range(4):
        flattening = tangent.cyclic_flattening(tensor, p)
        selected = list(flattening.to_DM().rref()[1])
        frame = flattening[:, selected]
        assert len(selected) == 6
        old_frame = sp.Matrix([row for _, row in relations[p]]).T
        assert frame.row_join(old_frame).to_DM().rank() == 6
        frames.append(frame)
        columns.append(selected)

    factor_ranks = []
    for p in range(4):
        others = [j for j in range(4) if j != p]
        flattening = sp.zeros(4, 64)
        for address, word in enumerate(tangent.WORDS):
            column = 16*word[others[0]]+4*word[others[1]]+word[others[2]]
            flattening[word[p], column] = tensor[address]
        factor_ranks.append(flattening.to_DM().rank())
    assert factor_ranks == [4]*4
    report('QQ full candidate tangent 77, orbit 61, quotient 16')
    return {
        'tensor': tensor, 'relations': relations, 'constraints': constraints,
        'orbit_basis': orbit_basis, 'representatives': quotient,
        'characters': records, 'relation_frames': frames,
        'relation_columns': columns, 'factor_ranks': factor_ranks}


def exact_color_zero_jet(relations, maximum, report):
    """All degreewise word quotients over QQ[epsilon]/epsilon^2.

    Base relations and their first derivatives have the same Klein color.
    Only unit minors of the constant relation matrices are inverted.
    Every row, including each unselected row, is checked against the
    resulting dual-number projection.
    """
    basis = {(p, 0, h): [()] if h == 0 else []
             for p, h in product(range(4), repeat=2)}
    prepend = {}
    witnesses = []

    @cache
    def image(p, word):
        if not word:
            return sp.ones(1, 1), sp.zeros(1, 1)
        h = reduce(xor, word, 0)
        q0, q1 = prepend[p, len(word), h, word[0]]
        v0, v1 = image((p+1) % 4, word[1:])
        return multiply(q0, v0), multiply(q1, v0)+multiply(q0, v1)

    for n in range(1, maximum+1):
        for p, h in product(range(4), repeat=2):
            words = [(a,)+word for a in range(4)
                     for word in basis[(p+1) % 4, n-1, h ^ a]]
            offsets = [sum(word[0] < a for word in words) for a in range(5)]
            rows0, rows1 = [], []
            if n >= 2:
                for color, relation0, relation1 in relations[p]:
                    for tail in basis[(p+2) % 4, n-2, h ^ color]:
                        v0 = sp.zeros(1, len(words))
                        v1 = sp.zeros(1, len(words))
                        for address in range(16):
                            c0, c1 = relation0[address], relation1[address]
                            if not (c0 or c1):
                                continue
                            a, b = divmod(address, 4)
                            w0, w1 = image((p+1) % 4, (b,)+tail)
                            v0[:, offsets[a]:offsets[a+1]] += c0*w0.T
                            v1[:, offsets[a]:offsets[a+1]] += c1*w0.T+c0*w1.T
                        rows0.append(v0)
                        rows1.append(v1)
            m0 = sp.Matrix.vstack(*rows0) if rows0 else sp.zeros(0, len(words))
            m1 = sp.Matrix.vstack(*rows1) if rows1 else sp.zeros(0, len(words))
            reduced, pivots = m0.to_DM().rref()
            reduced, pivots = reduced.to_Matrix(), list(pivots)
            free = [j for j in range(len(words)) if j not in pivots]
            q0 = sp.zeros(len(free), len(words))
            q1 = sp.zeros(len(free), len(words))
            for j, column in enumerate(free):
                q0[j, column] = 1
            for j, column in enumerate(pivots):
                q0[:, column] = -reduced[j, free].T
            selected_rows = []
            if pivots:
                selected_rows = list(m0.T.to_DM().rref()[1])
                minor = m0[selected_rows, pivots]
                values = -multiply(multiply(q0, m1[selected_rows, :].T),
                                   minor.T.inv())
                for j, column in enumerate(pivots):
                    q1[:, column] = values[:, j]
            assert multiply(q0, m0.T).is_zero_matrix
            assert (multiply(q1, m0.T)+multiply(q0, m1.T)).is_zero_matrix
            basis[p, n, h] = [words[j] for j in free]
            for a in range(4):
                prepend[p, n, h, a] = (
                    q0[:, offsets[a]:offsets[a+1]],
                    q1[:, offsets[a]:offsets[a+1]])
            witnesses.append({
                'start': p, 'degree': n, 'color': h,
                'dimension': len(free), 'relation_rank': len(pivots),
                'minor_rows': selected_rows, 'minor_columns': pivots,
                'constant_relation_sha256': euler.matrix_digest(m0),
                'derivative_relation_sha256': euler.matrix_digest(m1),
                'derivative_projection_sha256': euler.matrix_digest(q1)})
        assert all(sum(len(basis[p, n, h]) for h in range(4)) == comb(n+3, 3)
                   for p in range(4))
        report(f'QQ dual-number flat word quotients through degree {n}')
    return basis, image, witnesses


def compute_certificate(report=lambda _: None):
    data = candidate_at_c(report)
    parameter, curve = same_completion_curve()
    at_c = curve.subs(parameter, PARAMETER)
    direction = curve.diff(parameter).subs(parameter, PARAMETER)
    assert at_c == data['tensor']
    assert (data['constraints']*direction).is_zero_matrix
    assert all(not direction[j] for j, word in enumerate(tangent.WORDS)
               if tangent.color(word))
    curve_ranks = [tangent.cyclic_flattening(curve, p).to_DM().rank()
                   for p in range(4)]
    assert curve_ranks == [6]*4
    for word in tangent.WORDS:
        i, j, k, ell = word
        assert sp.cancel(curve[tangent.ADDRESSES[word]]
                         -curve[tangent.ADDRESSES[k, j, i, ell]]) == 0
    report('same-completion QQ(t) rank and symmetry identities verified')

    relations = []
    for p in range(4):
        r0 = data['relation_frames'][p]
        r1 = tangent.cyclic_flattening(direction, p)[:, data['relation_columns'][p]]
        rules = []
        for j in range(6):
            color = next(i//4 ^ (i % 4) for i in range(16) if r0[i, j])
            assert all(not r0[i, j] or (i//4 ^ (i % 4)) == color for i in range(16))
            assert all(not r1[i, j] or (i//4 ^ (i % 4)) == color for i in range(16))
            rules.append((color, list(r0[:, j]), list(r1[:, j])))
        relations.append(rules)
    basis, image, path_witnesses = exact_color_zero_jet(relations, 5, report)
    old_basis, _ = point.paths(data['relations'], 5)
    assert basis == old_basis

    # Quadraticity at c is an open condition on the exact rank stratum.
    dual = point.quadratic_dual(data['relations'])
    dual_basis, dual_image = point.paths(dual, 5)
    dual_dimensions = [[sum(len(dual_basis[p, n, h]) for h in range(4))
                        for n in range(6)] for p in range(4)]
    assert dual_dimensions == [[1, 4, 6, 4, 1, 0]]*4
    pairings = point.frobenius_ranks(dual_basis, dual_image)

    blocks, center_forms, records = [], [], []
    for h in range(4):
        m0 = family.commuting_matrix(basis, lambda p, w: image(p, w)[0], h)
        m1 = family.commuting_matrix(basis, lambda p, w: image(p, w)[1], h)
        centers = euler.rational_kernel(m0)
        inner, old_centers, _, diagonal = euler.inner_and_euler(
            basis, lambda p, w: image(p, w)[0], h)
        assert inner == m0 and old_centers == centers
        values = multiply(m1, centers)
        columns = list(m0.to_DM().rref()[1])
        frame = m0[:, columns]
        rows = list(frame.T.to_DM().rref()[1])
        coordinates = multiply(frame[rows, :].inv(), values[rows, :])
        residual = values-multiply(frame, coordinates)
        assert residual[rows, :].is_zero_matrix
        kernel = euler.rational_kernel(residual)
        assert multiply(residual, kernel).is_zero_matrix
        blocks.append(residual)
        center_forms.extend(euler.central_word_forms(centers, diagonal, h))
        records.append({
            'color': h, 'commutator_shape': list(m0.shape),
            'commutator_rank': len(columns), 'center_dimension': centers.cols,
            'obstruction_rank': residual.to_DM().rank(),
            'liftable_center_dimension': kernel.cols,
            'liftable_kernel': euler.serialize_matrix(kernel),
            'normal_matrix': euler.serialize_matrix(residual),
            'commutator_sha256': euler.matrix_digest(m0),
            'commutator_derivative_sha256': euler.matrix_digest(m1)})
        report(f'color {h}: center {centers.cols}, obstruction '
               f'{records[-1]["obstruction_rank"]}, liftable {kernel.cols}')
    assert [r['commutator_rank'] for r in records] == [33, 38, 32, 32]
    assert [r['center_dimension'] for r in records] == [3, 2, 0, 0]
    assert [r['obstruction_rank'] for r in records] == [2, 0, 0, 0]
    block = sp.diag(*blocks)
    joint_kernel = euler.rational_kernel(block)
    expected_kernel = sp.Matrix([
        [sp.Rational(29452978383750, 111243553349257), 0, 0],
        [sp.Rational(292387050, 48011891821), 0, 0],
        [1, 0, 0], [0, 1, 0], [0, 0, 1]])
    assert joint_kernel == expected_kernel
    assert block.to_DM().rank() == 2

    full_basis = data['orbit_basis'].row_join(data['representatives'])
    rows = list(full_basis.T.to_DM().rref()[1])
    coefficients = multiply(full_basis[rows, :].inv(), direction[rows, :])
    assert multiply(full_basis, coefficients) == direction

    return {
        'parameter': str(PARAMETER), 'branch': 'same completion', 'field': 'QQ',
        'curve_parameter': str(parameter), 'curve_tensor': [str(x) for x in curve],
        'curve_cyclic_flattening_ranks_over_QQt': curve_ranks,
        'curve_even_position_exchange': True,
        'curve_tangent_at_c': [str(x) for x in direction],
        'candidate_constraint_shape': list(data['constraints'].shape),
        'candidate_constraint_rank': 179, 'candidate_tangent_dimension': 77,
        'orbit_dimension': 61, 'quotient_dimension': 16,
        'candidate_characters': data['characters'],
        'candidate_constraint_sha256': euler.matrix_digest(data['constraints']),
        'quotient_representatives': euler.serialize_matrix(data['representatives']),
        'quotient_direction': [str(x) for x in coefficients[61:, :]],
        'factor_flattening_ranks': data['factor_ranks'],
        'dual_dimensions_at_c': dual_dimensions, 'dual_pairing_ranks_at_c': pairings,
        'center_obstructions_by_character': records,
        'normal_rank': 2, 'liftable_center_dimension': 3,
        'liftable_kernel': euler.serialize_matrix(joint_kernel),
        'center_basis': [euler.encode_center(h, forms) for h, forms in center_forms],
        'first_order_flat_path_witnesses': path_witnesses,
        'scope': 'Exact first-order QQ obstruction along one explicit curve in the '
                 'full candidate tangent at c=123/196. The full tangent has dimension '
                 '77, but this script does not directly compute its entire center '
                 'obstruction map. Its rank-one image and the dimension-76 kernel '
                 'are mathematical consequences of the separately certified '
                 'alternating-evaluation kernel and this nonzero obstruction. '
                 'The independently known AS property at c is not re-proved. '
                 'The rank-two center obstruction gives an upper bound three '
                 'for the image of relative quartic centers over the full '
                 'candidate; no equality or higher-order lifting is asserted.'}


def compute_generic_certificate(report=lambda _: None):
    """Generic centers of the same-completion curve, regular at c.

    This finite calculation checks A through degree five, the full finite
    quadratic dual, and all quartic commutators over QQ(t).  Generic AS
    regularity is not inferred from the finite list of dimensions: the
    paper obtains it by generization from the independently certified AS
    point c and the finite bar-open conditions.
    """
    parameter, curve = same_completion_curve()
    gram = sp.Matrix(16, 16, list(curve))
    curve_ranks = [tangent.cyclic_flattening(curve, p).to_DM().rank()
                   for p in range(4)]
    assert curve_ranks == [6]*4
    for i, j, k, ell in tangent.WORDS:
        assert sp.cancel(curve[tangent.ADDRESSES[i, j, k, ell]]
                         -curve[tangent.ADDRESSES[k, j, i, ell]]) == 0
    relations = point.relations_from_gram(gram)
    basis, image = point.paths(relations, 5)
    dimensions = [[sum(len(basis[p, n, h]) for h in range(4))
                   for n in range(6)] for p in range(4)]
    assert dimensions == [[comb(n+3, 3) for n in range(6)]]*4
    report('QQ(t) same-completion path quotients through degree five')

    base_gram, base_relations, _ = family.family_input(PARAMETER)
    assert gram.subs(parameter, PARAMETER) == base_gram
    base_basis, base_image = point.paths(base_relations, 5)
    base_dimensions = [[sum(len(base_basis[p, n, h]) for h in range(4))
                        for n in range(6)] for p in range(4)]
    assert base_dimensions == dimensions

    field = sp.QQ.frac_field(parameter)
    records, specialized_coordinates = [], []
    for h in range(4):
        matrix = family.commuting_matrix(basis, image, h)
        raw = matrix.to_DM().nullspace().to_Matrix().T
        normalized = sp.zeros(raw.rows, raw.cols)
        for j in range(raw.cols):
            last = next(value for value in reversed(list(raw[:, j])) if value)
            normalized[:, j] = raw[:, j].applyfunc(lambda value: sp.cancel(value/last))
        assert (matrix.to_DM().convert_to(field)
                *normalized.to_DM().convert_to(field)).is_zero_matrix
        assert normalized.cols == [1, 2, 0, 0][h]
        report(f'QQ(t) color {h}: {normalized.cols} exact normalized quartic centers')

        generic_diagonal = [(p, word) for p in range(4) for word in basis[p, 4, h]]
        assert len(generic_diagonal) == normalized.rows
        forms = euler.central_word_forms(normalized, generic_diagonal, h)
        reduced_columns = sp.zeros(sum(len(base_basis[p, 4, h]) for p in range(4)),
                                   normalized.cols)
        offsets = [sum(len(base_basis[p, 4, h]) for p in range(q)) for q in range(5)]
        for row, (p, word) in enumerate(generic_diagonal):
            for j in range(normalized.cols):
                coefficient = normalized[row, j].subs(parameter, PARAMETER)
                assert coefficient.is_Rational
                reduced_columns[offsets[p]:offsets[p+1], j] += coefficient*base_image(p, word)
        base_matrix = family.commuting_matrix(base_basis, base_image, h)
        base_centers = euler.rational_kernel(base_matrix)
        assert multiply(base_matrix, reduced_columns).is_zero_matrix
        if base_centers.cols:
            selected_rows = list(base_centers.T.to_DM().rref()[1])
            coordinates = multiply(base_centers[selected_rows, :].inv(),
                                   reduced_columns[selected_rows, :])
        else:
            coordinates = sp.zeros(0, normalized.cols)
        assert multiply(base_centers, coordinates) == reduced_columns
        assert coordinates.to_DM().rank() == normalized.cols
        specialized_coordinates.append(coordinates)
        records.append({
            'color': h, 'generic_center_dimension': normalized.cols,
            'commutator_shape': list(matrix.shape),
            'normalized_centers': [euler.encode_center(character, positions)
                                   for character, positions in forms],
            'coefficients_regular_at_c': True,
            'specialized_center_coordinates': euler.serialize_matrix(coordinates),
            'specialized_rank': coordinates.to_DM().rank()})

    specialization = sp.diag(*specialized_coordinates)
    expected_kernel = sp.Matrix([
        [sp.Rational(29452978383750, 111243553349257), 0, 0],
        [sp.Rational(292387050, 48011891821), 0, 0],
        [1, 0, 0], [0, 1, 0], [0, 0, 1]])
    assert specialization.shape == (5, 3)
    assert specialization.to_DM().rank() == 3
    assert expected_kernel.row_join(specialization).to_DM().rank() == 3
    report('three generic center sections specialize independently to the obstruction kernel')

    dual = point.quadratic_dual(relations)
    dual_basis, dual_image = point.paths(dual, 5)
    dual_dimensions = [[sum(len(dual_basis[p, n, h]) for h in range(4))
                        for n in range(6)] for p in range(4)]
    assert dual_dimensions == [[1, 4, 6, 4, 1, 0]]*4
    pairings = point.frobenius_ranks(dual_basis, dual_image)
    report('QQ(t) full finite quadratic dual and Frobenius pairings')

    return {
        'mode': 'generic same completion', 'field': 'QQ(t)',
        'parameter': str(parameter), 'certified_special_parameter': str(PARAMETER),
        'curve_tensor': [str(value) for value in curve],
        'curve_cyclic_flattening_ranks_over_QQt': curve_ranks,
        'curve_even_position_exchange': True,
        'dimensions_A_through_five': dimensions,
        'dimensions_A_at_c_through_five': base_dimensions,
        'dual_dimensions_through_five': dual_dimensions,
        'dual_pairing_ranks': pairings,
        'quartic_center_dimensions': [record['generic_center_dimension'] for record in records],
        'centers': records,
        'specialized_center_coordinates': euler.serialize_matrix(specialization),
        'specialized_center_span_equals_first_order_kernel': True,
        'scope': 'QQ(t) finite word, quadratic-dual, and full quartic-center calculation. '
                 'All three normalized center sections have coefficients regular at c '
                 'and specialize independently. Equality of generic and special '
                 'degree-five dimensions gives local flatness at c, so their '
                 'commutator identities extend over a neighborhood of c on this '
                 'curve. Generic AS regularity is a separate theoretical consequence '
                 'of generization from the independently known AS point c through '
                 'all finite bar-open conditions, not a conclusion from the '
                 'computed degree-five dimensions alone. No global classification '
                 'of special parameters on the same-completion curve is claimed.'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--certificate-json', type=Path)
    parser.add_argument('--generic', action='store_true',
                        help='reconstruct QQ(t) centers of the same-completion curve')
    args = parser.parse_args()
    started = perf_counter()

    def report(message):
        print(f'{perf_counter()-started:.3f}s: {message}', flush=True)

    certificate = (compute_generic_certificate(report) if args.generic
                   else compute_certificate(report))
    canonical = json.dumps(certificate, sort_keys=True, separators=(',', ':'))
    digest = hashlib.sha256(canonical.encode()).hexdigest()
    if args.certificate_json:
        args.certificate_json.parent.mkdir(parents=True, exist_ok=True)
        args.certificate_json.write_text(json.dumps(certificate, indent=2, sort_keys=True)+'\n')
    summary = ({'quartic_center_dimensions': certificate['quartic_center_dimensions'],
                'specialized_center_rank': 3} if args.generic else
               {'candidate_tangent_dimension': 77, 'orbit_dimension': 61,
                'normal_rank': 2, 'liftable_center_dimension': 3})
    print(json.dumps({
        'status': 'PASS', 'elapsed_seconds': round(perf_counter()-started, 3),
        **summary,
        'certificate_sha256': digest}, indent=2))


if __name__ == '__main__':
    main()
