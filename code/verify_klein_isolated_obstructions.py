#!/usr/bin/env python3
"""Four isolated exponential-growth fibres of the two-parameter Klein family.

Raw rational tensors are rebuilt at every point.  At two even-position
points, simultaneous rank-two evaluations give a free cyclic-quiver
quotient with arrow dimensions (1,2,1,2).  At the other two points the
checked hypotheses of the odd-position free-corner lemma apply.  Exact
Koszul complexes determine the first obstruction; finite dimensions alone
are not used to infer Koszulity or exponential growth.

as-decidability, 2026-12-11 / v0.23.
"""

import argparse
import hashlib
from itertools import product
import json
from pathlib import Path
from time import perf_counter

import sympy as sp

import klein_bivariate_inputs as inputs
import verify_indexed_klein_certificate as point
from verify_klein_boundary import dimensions, koszul_components


POINTS = (
    ('294/625', '14/25', 0, 3, '2/125'),
    ('8/3', '4/3', 0, 2, '2/9'),
    ('7/5', '7/10', 1, 2, '5/21'),
    ('10/3', '250/63', 3, 3, '1/2'),
)


def evaluation(component, y):
    return sp.Matrix.vstack(*[
        (sp.Matrix(4, 4, row).T*y).T for _, row in component])


def rank_witness(matrix, field):
    domain = matrix.to_DM().convert_to(field)
    columns = list(domain.rref()[1])
    rows = list(domain.extract(list(range(matrix.rows)), columns).transpose().rref()[1])
    determinant = field.to_sympy(domain.extract(rows, columns).det())
    assert determinant != 0
    return {'rank': len(rows), 'rows': rows, 'columns': columns,
            'determinant': str(determinant)}


def encode(matrix):
    return [[str(entry) for entry in row] for row in matrix.tolist()]


def compute_point(specification, report=lambda _: None, *, maximum=7):
    u_text, t_text, position, coordinate, square_text = specification
    uv, tv, square = map(sp.Rational, (u_text, t_text, square_text))
    (u, t), tensor = inputs.bivariate_tensor()
    tensor = tensor.subs({u: uv, t: tv})
    assert all(value.is_Rational for value in tensor)
    gram = sp.Matrix(16, 16, list(tensor))
    frame_witness = rank_witness(gram, sp.QQ)
    assert frame_witness['rank'] == 6
    relations = point.relations_from_gram(gram)
    flip = [4*b+a for a, b in product(range(4), repeat=2)]
    for even in (0, 2):
        assert relations[even+1] == [
            (color, [row[j] for j in flip]) for color, row in relations[even]]
    assert all(tensor[64*a+16*b+4*c+d] == tensor[64*c+16*b+4*a+d]
               for a, b, c, d in product(range(4), repeat=4))

    root = sp.sqrt(square)
    field = sp.QQ.algebraic_field(root)
    y = sp.zeros(4, 1)
    y[0], y[coordinate] = 1, root
    matrix = evaluation(relations[position], y)
    witness = rank_witness(matrix, field)
    assert witness['rank'] == 2
    obstruction = {
        'evaluation_position': position, 'square': str(square),
        'point': list(map(str, y)), 'matrix': encode(matrix),
        'rank_witness': witness,
    }
    if position == 0:
        # The SAME functional y works on R0 and R2.  Quotienting every
        # arrow space makes all quadratic relations vanish, so no further
        # corner ideal or arrow inversion is involved.
        matrices = [evaluation(relations[p], y) for p in (0, 2)]
        kernels = []
        for m in matrices:
            assert m.to_DM().convert_to(field).rank() == 2
            kernel = m.to_DM().convert_to(field).nullspace().to_Matrix().T
            assert kernel.shape == (4, 2)
            assert (m*kernel).applyfunc(sp.simplify).is_zero_matrix
            kernels.append(kernel)
        projections = [y.T, kernels[0].T, y.T, kernels[1].T]
        assert [m.to_DM().convert_to(field).rank() for m in projections] == [1, 2, 1, 2]
        for p in range(4):
            image = sp.kronecker_product(projections[p], projections[(p+1) % 4])
            for _, row in relations[p]:
                assert (image*sp.Matrix(row)).to_DM().convert_to(field).is_zero_matrix
        obstruction.update({
            'method': 'free cyclic-quiver quotient',
            'arrow_dimensions': [1, 2, 1, 2],
            'all_relation_images_zero': True,
            'arrow_projection_matrices': [encode(m) for m in projections],
            'free_corner_generator_dimension': 4,
        })
    else:
        obstruction.update({
            'method': 'kro-rank-free-corner',
            'flattening_rank_six_checked': True,
            'even_position_swap_checked': True,
            'paired_relation_transposes_checked': True,
            'free_corner_generator_lower_bound': 4,
        })
    obstruction['free_generator_degree'] = 4
    report(f'({uv},{tv}): rank-two free-corner certificate')

    ab, ai = point.paths(relations, maximum)
    profile = dimensions(ab, maximum)
    standard = [1, 4, 10, 20, 35, 56, 84]
    last = [128, 138, 128, 138] if position == 0 else [138, 128, 138, 128]
    assert profile == [(standard+[last[p]])[:maximum+1] for p in range(4)]
    eb, ei = point.paths(point.quadratic_dual(relations), 5)
    dual_profile = dimensions(eb, 5)
    assert dual_profile == [[1, 4, 6, 4, 1, 0]]*4
    frobenius = point.frobenius_ranks(eb, ei)
    records = koszul_components(ab, ai, eb, ei, maximum, 4)
    for record in records:
        for component in record['components']:
            if record['internal_degree'] <= 6:
                assert component['homology'] == [0]*5
            else:
                expected = [0, 0, last[component['start']]-120, 0, 0]
                assert component['homology'] == expected
    if maximum == 7:
        assert any(any(c['homology']) for c in records[-1]['components'])
    report(f'({uv},{tv}): exact Koszul complex through internal degree {maximum}')
    return {
        'parameter_point': [str(uv), str(tv)], 'field': 'QQ with displayed quadratic extension',
        'flattening_rank_witness': frame_witness,
        'growth_obstruction': obstruction,
        'ambient_dimensions': profile, 'dual_dimensions': dual_profile,
        'frobenius_pairing_ranks': frobenius, 'koszul_complex': records,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--maximum', type=int, choices=[6, 7], default=7)
    parser.add_argument('--certificate-json', type=Path)
    args = parser.parse_args()
    started = perf_counter()
    def report(message):
        print(f'{perf_counter()-started:.3f}s: {message}', flush=True)
    certificate = {
        'points': [compute_point(p, report, maximum=args.maximum) for p in POINTS],
        'scope': 'All four fibres have exponential growth by the explicitly '
                 'verified free-quotient/free-corner hypotheses. Their finite '
                 'Koszul complexes are exact through degree six and first fail '
                 'in degree seven when that degree is requested. These facts '
                 'do not classify any unexamined parameter.'}
    canonical = json.dumps(certificate, sort_keys=True, separators=(',', ':'))
    digest = hashlib.sha256(canonical.encode()).hexdigest()
    if args.certificate_json:
        args.certificate_json.parent.mkdir(parents=True, exist_ok=True)
        args.certificate_json.write_text(json.dumps(certificate, indent=2)+'\n')
    report(f'PASS SHA256 {digest}')


if __name__ == '__main__':
    main()
