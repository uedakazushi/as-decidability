#!/usr/bin/env python3
"""Exact free-corner quotient certificate for the Klein fiber t=1/2.

All ranks are computed over QQ(sqrt(3)).  The paper proves that the verified
zero relations at positions 0 and 1 isolate the four-step blocks, so that
their four-dimensional quotient generates a free corner in every degree.
"""

import argparse
import hashlib
import json
from pathlib import Path
from time import perf_counter

import sympy as sp
import verify_klein_boundary as boundary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--certificate-json', type=Path)
    args = parser.parse_args()
    started = perf_counter()
    root_three = sp.sqrt(3)
    field = sp.QQ.algebraic_field(root_three)

    def exact(matrix):
        return matrix.to_DM().convert_to(field)

    _, relations = boundary.input_at(sp.Rational(1, 2))
    relation_columns = [sp.Matrix([row for _, row in part]).T for part in relations]
    assert all(exact(matrix).rank() == 6 for matrix in relation_columns)
    y = sp.Matrix([1, 0, root_three/3, 0])
    line = sp.Matrix([[1, 0], [0, 1], [-root_three/6, 0], [0, -root_three/5]])
    evaluation = sp.Matrix.vstack(*[(sp.Matrix(4, 4, column).T*y).T
                                    for column in relation_columns[1].columnspace()])
    assert exact(evaluation).rank() == 2
    assert exact(evaluation*line).is_zero_matrix
    projections = [line.T, y.T, line.T, sp.eye(4)]
    assert [exact(matrix).rank() for matrix in projections] == [2, 1, 2, 4]
    images = [exact(sp.kronecker_product(projections[i], projections[(i+1) % 4])
                    *relation_columns[i]).to_Matrix() for i in range(4)]
    ranks = [exact(matrix).rank() for matrix in images]
    assert ranks == [0, 0, 4, 4]
    assert exact(images[0]).is_zero_matrix and exact(images[1]).is_zero_matrix
    block_relations = sp.Matrix.hstack(sp.kronecker_product(images[2], sp.eye(2)),
                                      sp.kronecker_product(sp.eye(2), images[3]))
    assert block_relations.shape == (16, 24)
    assert exact(block_relations).rank() == 12
    _, pivots = exact(block_relations.T).rref()
    free = [i for i in range(16) if i not in pivots]
    assert len(free) == 4
    generators = [[i//8, (i//2) % 4, i % 2, 0] for i in free]
    certificate = {
        'parameter': '1/2', 'coefficient_field': 'QQ(sqrt(3))',
        'point': [str(value) for value in y],
        'line_columns': [[str(value) for value in line.row(i)] for i in range(4)],
        'arrow_dimensions': [2, 1, 2, 4], 'projected_relation_ranks': ranks,
        'projected_relations': [[[str(value) for value in matrix.row(i)]
                                for i in range(matrix.rows)] for matrix in images],
        'block_relation_rank': 12, 'block_quotient_dimension': 4,
        'four_step_generator_words': generators,
        'scope': 'Exact finite quotient data. The all-degree free tensor algebra, exponential growth, and failure of center finiteness follow from the block-ideal proof in the paper.'}
    canonical = json.dumps(certificate, sort_keys=True, separators=(',', ':'))
    digest = hashlib.sha256(canonical.encode()).hexdigest()
    if args.certificate_json:
        args.certificate_json.parent.mkdir(parents=True, exist_ok=True)
        args.certificate_json.write_text(json.dumps(certificate, indent=2, sort_keys=True)+'\n')
    print(json.dumps({'status': 'PASS', 'seconds': round(perf_counter()-started, 3),
                      'projected_relation_ranks': ranks, 'block_relation_rank': 12,
                      'free_generators': generators, 'certificate_sha256': digest}, indent=2))


if __name__ == '__main__':
    main()
