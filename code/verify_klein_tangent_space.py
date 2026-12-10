#!/usr/bin/env python3
"""Exact first-order tensor candidates at the indexed Klein point t=2.

as-decidability, 2026-12-10 / v0.15.

Coordinates are (i,j,k,l) in lexicographic order, address
64*i + 16*j + 4*k + l.  The cyclic flattening at p has row
(word[p],word[p+1]) and column (word[p+2],word[p+3]), indices modulo 4.
Every rank and vector identity in this file is over QQ.

The rank-6 determinantal deformation equations have a 76-dimensional
tangent kernel; the GL(4)^4 orbit has dimension 61.  These dimensions
were already obtained in nc-p3; this file is an independent check using
the maintained as-decidability input.  A tangent dimension alone does
not establish smoothness, an actual family, or coverage of a component.

The API candidate_tangent_data() exposes all 15 orbit-quotient
representatives and their Klein-character support for center lifting.
"""

import argparse
from functools import cache
import hashlib
from itertools import product
import json
from pathlib import Path
from time import perf_counter

import sympy as sp

import verify_klein_family as family
import verify_indexed_klein_certificate as point


WORDS = tuple(product(range(4), repeat=4))
ADDRESSES = {word: i for i, word in enumerate(WORDS)}
NCP3_COMMIT = '9cf1a65a747d259e2f2dcf86189775659a1ed654'


def color(word):
    return word[0] ^ word[1] ^ word[2] ^ word[3]


def cyclic_flattening(vector, shift):
    """Return the 16 by 16 cyclic flattening, without imposing symmetry."""
    matrix = sp.zeros(16)
    for address, word in enumerate(WORDS):
        cyclic = word[shift:] + word[:shift]
        matrix[4*cyclic[0]+cyclic[1], 4*cyclic[2]+cyclic[3]] = vector[address]
    return matrix


def normalized_kernel(matrix):
    """Columns span ker(matrix), normalized at their final nonzero entry."""
    rows = matrix.to_DM().nullspace().to_Matrix()
    return sp.Matrix(rows.cols, rows.rows,
                     lambda i, j: rows[j, i]/next(x for x in reversed(list(rows.row(j))) if x))


def rank_tangent_block(vector, shift):
    matrix = cyclic_flattening(vector, shift)
    left = normalized_kernel(matrix.T)
    right = normalized_kernel(matrix)
    assert left.shape == right.shape == (16, 10)
    assert (left.T*matrix).is_zero_matrix
    assert (matrix*right).is_zero_matrix
    block = sp.Matrix([
        [left[4*cyclic[0]+cyclic[1], a]*right[4*cyclic[2]+cyclic[3], b]
         for word in WORDS for cyclic in [word[shift:]+word[:shift]]]
        for a in range(10) for b in range(10)])
    return block, left, right


def orbit_directions(vector):
    """Columns indexed by (position, output letter, input letter)."""
    return sp.Matrix([
        [vector[ADDRESSES[word[:p]+(k,)+word[p+1:]]] if word[p] == j else 0
         for p in range(4) for j, k in product(range(4), repeat=2)]
        for word in WORDS])


@cache
def candidate_tangent_data():
    """Return exact matrices for first-order candidate deformations.

    tensor: 256 by 1; constraint_matrix: 200 by 256;
    tangent_basis: 256 by 76; orbit_matrix: 256 by 64;
    representatives: 256 by 15, ordered by colors 0,1,2,3.
    representative_names gives the corresponding stable column labels.
    relation_frames[p] is a 16 by 6 column basis for A's quadratic
    relations; relation_columns[p] records its cyclic-flattening columns.
    For a tangent vector v, its derivative frame is the same selected
    columns of cyclic_flattening(v,p).  No even-position symmetry is
    imposed on v.
    """
    gram, relations, second = family.family_input(sp.Integer(2))
    tensor = sp.Matrix(list(gram))
    blocks, left_kernels, right_kernels = [], [], []
    for shift in range(2):
        block, left, right = rank_tangent_block(tensor, shift)
        assert block.to_DM().rank() == 100
        blocks.append(block)
        left_kernels.append(left)
        right_kernels.append(right)
    constraints = sp.Matrix.vstack(*blocks)
    assert constraints.to_DM().rank() == 180
    orbit = orbit_directions(tensor)
    assert orbit.to_DM().rank() == 61
    assert (constraints*orbit).is_zero_matrix

    tangent_parts, representatives, names, character_data = [], [], [], []
    orbit_pivots = list(orbit.to_DM().rref()[1])
    orbit_basis = orbit[:, orbit_pivots]
    for h in range(4):
        addresses = [i for i, word in enumerate(WORDS) if color(word) == h]
        part = constraints[:, addresses]
        local_tangent = normalized_kernel(part)
        local_orbit = orbit[addresses, :]
        pivots = list(local_orbit.to_DM().rref()[1])
        local_orbit_basis = local_orbit[:, pivots]
        combined = local_orbit_basis.row_join(local_tangent)
        joint_pivots = list(combined.to_DM().rref()[1])
        quotient_columns = [j-len(pivots) for j in joint_pivots if j >= len(pivots)]
        local_representatives = local_tangent[:, quotient_columns]
        tangent = sp.zeros(256, local_tangent.cols)
        quotient = sp.zeros(256, local_representatives.cols)
        for i, address in enumerate(addresses):
            tangent[address, :] = local_tangent[i, :]
            quotient[address, :] = local_representatives[i, :]
        tangent_parts.append(tangent)
        representatives.append(quotient)
        names.extend(f'color{h}_{j}' for j in range(quotient.cols))
        character_data.append({
            'color': h, 'constraint_rank': part.to_DM().rank(),
            'tangent_dimension': local_tangent.cols,
            'orbit_rank': len(pivots), 'quotient_dimension': quotient.cols,
            'selected_local_tangent_columns': quotient_columns})
    tangent = sp.Matrix.hstack(*tangent_parts)
    quotient = sp.Matrix.hstack(*representatives)
    assert tangent.shape == (256, 76) and quotient.shape == (256, 15)
    assert [r['tangent_dimension'] for r in character_data] == [18, 18, 20, 20]
    assert [r['orbit_rank'] for r in character_data] == [13, 16, 16, 16]
    assert [r['quotient_dimension'] for r in character_data] == [5, 2, 4, 4]
    assert (constraints*tangent).is_zero_matrix
    assert (constraints*quotient).is_zero_matrix
    assert orbit_basis.row_join(quotient).to_DM().rank() == 76

    relation_frames, relation_columns = [], []
    for shift in range(4):
        flattening = cyclic_flattening(tensor, shift)
        assert flattening.to_DM().rank() == 6
        columns = list(flattening.to_DM().rref()[1])
        frame = flattening[:, columns]
        old_frame = sp.Matrix([row for _, row in relations[shift]]).T
        assert old_frame.row_join(frame).to_DM().rank() == 6
        relation_frames.append(frame)
        relation_columns.append(columns)

    # The rank-one and rank-three flattening conditions are open at w0.
    factor_ranks = []
    for position in range(4):
        others = [p for p in range(4) if p != position]
        flattening = sp.zeros(4, 64)
        for address, word in enumerate(WORDS):
            column = 16*word[others[0]]+4*word[others[1]]+word[others[2]]
            flattening[word[position], column] = tensor[address]
        factor_ranks.append(flattening.to_DM().rank())
    assert factor_ranks == [4]*4

    return {
        'tensor': tensor, 'gram': gram, 'second_completion': second,
        'constraint_matrix': constraints, 'tangent_basis': tangent,
        'orbit_matrix': orbit, 'orbit_basis': orbit_basis,
        'orbit_pivots': orbit_pivots, 'representatives': quotient,
        'representative_names': names, 'characters': character_data,
        'left_kernels': left_kernels, 'right_kernels': right_kernels,
        'relation_frames': relation_frames, 'relation_columns': relation_columns,
        'factor_ranks': factor_ranks}


def klein_tensor(u, v, s):
    """The rational second-completion construction, in fixed coordinates.

    The actual twelve-parameter construction and its defining identities
    are proved in nc-p3, sections/klein_two_doublets.tex,
    thm:klein-two-doublets-generic, at NCP3_COMMIT.  Here the formula is
    evaluated independently along every input coordinate curve and the
    rank and symmetry identities on those curves are checked exactly.
    """
    x, y = point.cross_blocks(u, v)
    second = point.other_completion(s, x, y).applyfunc(sp.cancel)

    def thick(block):
        return block.row_join(x).col_join(y.row_join(y*block.inv()*x))

    blocks = [thick(s), thick(second).T]

    def thin(i, j):
        return u[i, j-2] if i < 2 else v[i-2, j]

    def value(i, j, k, l):
        if i ^ j ^ k ^ l:
            return sp.Integer(0)
        h = i ^ j
        return sp.cancel(blocks[h][i, k] if h < 2 else thin(i, j)*thin(k, l ^ 1))

    vector = sp.Matrix([value(*word) for word in WORDS])
    assert all(sp.cancel(value(i, j, k, l)-value(k, j, i, l)) == 0
               for i, j, k, l in WORDS)
    assert all(cyclic_flattening(vector, p).to_DM().rank() == 6 for p in range(2))
    return vector


@cache
def klein_tangent_data():
    """Return the 12 input derivatives and their coordinates modulo orbit.

    parameter_names orders U00,U01,U10,U11,V00,...,S11.
    directions is 256 by 12; quotient_coordinates is 15 by 12 in the
    fixed representatives returned by candidate_tangent_data().
    Only color 0 occurs, where its rank-4 image has equation
    coordinate[2] = (14/25)*coordinate[0].
    """
    data = candidate_tangent_data()
    epsilon = sp.Symbol('epsilon')
    base = [sp.Matrix([[1, 2], [3, 5]]),
            sp.Matrix([[2, 3], [5, 7]]),
            sp.Matrix([[2, 1], [5, 3]])]
    directions, names = [], []
    for position, name in enumerate(('U', 'V', 'S')):
        for i, j in product(range(2), repeat=2):
            matrices = [a.copy() for a in base]
            matrices[position][i, j] += epsilon
            vector = klein_tensor(*matrices)
            assert vector.subs(epsilon, 0) == data['tensor']
            derivative = vector.diff(epsilon).subs(epsilon, 0)
            assert (data['constraint_matrix']*derivative).is_zero_matrix
            assert all(not derivative[k] for k, word in enumerate(WORDS) if color(word))
            directions.append(derivative)
            names.append(f'{name}{i}{j}')
    matrix = sp.Matrix.hstack(*directions)
    assert matrix.to_DM().rank() == 11
    joint = data['orbit_basis'].row_join(matrix)
    assert joint.to_DM().rank() == 65
    chosen = [j-61 for j in joint.to_DM().rref()[1] if j >= 61]
    assert chosen == [0, 1, 4, 8]

    # Redundancy: diagonal entries of U,V scale by lambda, off-diagonal
    # entries by lambda^{-1}, while S is fixed.  Cross blocks and all thin
    # products are unchanged, so this is an actual one-dimensional kernel.
    redundancy = sp.Matrix([1, -2, -3, 5, 2, -3, -5, 7, 0, 0, 0, 0])
    assert (matrix*redundancy).is_zero_matrix

    full_basis = data['orbit_basis'].row_join(data['representatives'])
    selected_rows = list(full_basis.T.to_DM().rref()[1])
    coordinates = full_basis[selected_rows, :].inv()*matrix[selected_rows, :]
    assert full_basis*coordinates == matrix
    quotient = coordinates[61:, :]
    assert quotient.to_DM().rank() == 4 and quotient[5:, :].is_zero_matrix
    equation = sp.Matrix([[-sp.Rational(14, 25), 0, 1, 0, 0]])
    assert (equation*quotient[:5, :]).is_zero_matrix
    partial_ranks = [data['orbit_basis'].row_join(matrix[:, start:start+4]).to_DM().rank()-61
                     for start in (0, 4, 8)]
    assert partial_ranks == [2, 2, 3]

    # Identify the previous one-parameter family tangent without changing
    # its normalization or the coordinates used for center lifting.
    old_vector = sp.Matrix(list(family.family_input(epsilon+2)[0]))
    assert old_vector.diff(epsilon).subs(epsilon, 0) == matrix[:, 8]
    return {'parameter_names': names, 'directions': matrix,
            'parameter_rank': 11, 'orbit_plus_parameter_rank': 65,
            'quotient_rank': 4, 'quotient_coordinates': quotient,
            'selected_parameters': [names[i] for i in chosen],
            'selected_parameter_indices': chosen,
            'parameter_redundancy': redundancy,
            'color0_image_equation': equation,
            'partial_quotient_ranks_U_V_S': partial_ranks}


def quadratic_candidate_certificate():
    """Verify the open quadraticity conditions at the base point itself."""
    relations = family.family_input(sp.Integer(2))[1]
    dual = point.quadratic_dual(relations)
    basis, image = point.paths(dual, 5)
    dimensions = [[sum(len(basis[p, n, h]) for h in range(4))
                   for n in range(6)] for p in range(4)]
    assert dimensions == [[1, 4, 6, 4, 1, 0]]*4
    pairing_ranks = point.frobenius_ranks(basis, image)
    return {'dual_dimensions': dimensions, 'pairing_ranks': pairing_ranks,
            'scope': 'Base-point quadraticity through degree 5 and Frobenius pairings. '
                     'Quadraticity is open on the rank stratum by the finite '
                     'quadratic-cover to apolar-quotient criterion in the paper.'}


def serialized_matrix(matrix):
    return {'rows': matrix.rows, 'columns': matrix.cols,
            'entries': [[str(x) for x in matrix.row(i)] for i in range(matrix.rows)]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--certificate-json', type=Path)
    args = parser.parse_args()
    started = perf_counter()
    data = candidate_tangent_data()
    klein = klein_tangent_data()
    quadratic = quadratic_candidate_certificate()
    certificate = {
        'coordinate_order': 'lexicographic (i,j,k,l), address=64*i+16*j+4*k+l',
        'field': 'QQ', 'constraint_rank': 180, 'tangent_dimension': 76,
        'orbit_rank': 61, 'quotient_dimension': 15,
        'characters': data['characters'], 'factor_ranks': data['factor_ranks'],
        'representative_names': data['representative_names'],
        'relation_columns': data['relation_columns'],
        'orbit_pivots': data['orbit_pivots'],
        'quadratic_candidate': quadratic,
        'klein': {key: serialized_matrix(value) if isinstance(value, sp.MatrixBase) else value
                  for key, value in klein.items()},
        'existing_sources': {
            'repository': 'uedakazushi/nc-p3', 'commit': NCP3_COMMIT,
            'tangent': 'sections/unrestricted_doublet_deformations.tex, thm:unrestricted-doublet',
            'construction': 'sections/klein_two_doublets.tex, thm:klein-two-doublets-generic',
            'four_moduli': 'sections/klein_generic_isomorphisms.tex, thm:klein-generic-period-four'},
        'matrices': {key: serialized_matrix(data[key]) for key in
                     ('tensor', 'constraint_matrix', 'tangent_basis',
                      'orbit_matrix', 'representatives')},
        'scope': 'Exact first-order determinantal equations and orbit quotient. '
                 'These dimensions are known in nc-p3. No smoothness or component '
                 'coverage is inferred from this computation alone.'}
    canonical = json.dumps(certificate, sort_keys=True, separators=(',', ':'))
    digest = hashlib.sha256(canonical.encode()).hexdigest()
    if args.certificate_json:
        args.certificate_json.parent.mkdir(parents=True, exist_ok=True)
        args.certificate_json.write_text(json.dumps(certificate, indent=2, sort_keys=True)+'\n')
    print(json.dumps({'status': 'PASS', 'elapsed_seconds': round(perf_counter()-started, 3),
                      'tangent_dimension': 76, 'orbit_rank': 61,
                      'characters': data['characters'],
                      'klein_parameter_rank': 11, 'klein_quotient_rank': 4,
                      'klein_selected_parameters': klein['selected_parameters'],
                      'certificate_sha256': digest}, indent=2))


if __name__ == '__main__':
    main()
