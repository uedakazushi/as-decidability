#!/usr/bin/env python3
"""Exact quartic-center structure at the certified Klein point t=2.

as-decidability, 2026-12-10 / v0.13.
Over QQ, the five quartic centers have one nondegenerate quadratic
relation.  In their full quotient, every four-step corner has degree-one
dimension 30 and degree-two dimension 1; the multiplication pairing is
symmetric and nonsingular.  This verifies a fixed-point structure and
does not assert a Clifford presentation or global AS recognition.

All inputs are reconstructed from the tracked family formula.  The
optional JSON keeps the small central relation and rank results, not
the regenerable path matrices or the four 30-by-30 pairing matrices.
Dependencies: SymPy and the adjacent verify_klein_boundary.py modules.
"""

import argparse
import hashlib
import json
from functools import reduce
from itertools import combinations_with_replacement, product
from math import comb, gcd
from pathlib import Path
from time import perf_counter

import sympy as sp

import verify_klein_boundary as boundary


def canonical_centers(basis, image):
    centers, normalizations = [], []
    for color in range(4):
        raw = boundary.point.commuting_space(basis, image, color, 0)
        pivots = [max(i for i in range(raw.rows)
                      if raw[i, j] and all(raw[i, k] == 0
                                          for k in range(raw.cols) if k != j))
                  for j in range(raw.cols)]
        kernel = sp.Matrix(raw.rows, raw.cols,
                           lambda i, j: raw[i, j]/raw[pivots[j], j])
        assert kernel[pivots, :] == sp.eye(raw.cols)
        sizes = [len(basis[i, 4, color]) for i in range(4)]
        offsets = [sum(sizes[:i]) for i in range(5)]
        normalizations.append({'color': color, 'dimension': raw.cols,
                               'free_rows': pivots})
        for column in range(kernel.cols):
            positions = [{word: kernel[offsets[i]+j, column]
                          for j, word in enumerate(basis[i, 4, color])
                          if kernel[offsets[i]+j, column]} for i in range(4)]
            for i, letter in product(range(4), repeat=2):
                difference = sp.zeros(len(basis[i, 5, color ^ letter]), 1)
                for word, coefficient in positions[i].items():
                    difference += coefficient*image(i, word+(letter,))
                for word, coefficient in positions[(i+1) % 4].items():
                    difference -= coefficient*image(i, (letter,)+word)
                assert difference.is_zero_matrix
            centers.append((color, positions))
    assert [row['dimension'] for row in normalizations] == [3, 2, 0, 0]
    return centers, normalizations


def quotient_projection(vectors, columns):
    if not vectors:
        return list(range(columns)), sp.eye(columns)
    matrix = sp.Matrix.hstack(*vectors).T
    reduced, pivots = matrix.to_DM().rref()
    reduced = reduced.to_Matrix()
    free = [i for i in range(columns) if i not in pivots]
    projection = sp.zeros(len(free), columns)
    for i, column in enumerate(free):
        projection[i, column] = 1
    for i, column in enumerate(pivots):
        for j, free_column in enumerate(free):
            projection[j, column] = -reduced[i, free_column]
    assert (projection*matrix.T).is_zero_matrix
    return free, projection


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--certificate-json', type=Path)
    args = parser.parse_args()
    started = perf_counter()

    def report(message):
        print(f'{perf_counter()-started:.2f}s: {message}', flush=True)

    _, relations = boundary.input_at(sp.Rational(2))
    basis, image = boundary.point.paths(relations, 8)
    dimensions = boundary.dimensions(basis, 8)
    assert dimensions == [[comb(n+3, 3) for n in range(9)]]*4
    report('all path quotients through degree eight reconstructed over QQ')
    centers, normalizations = canonical_centers(basis, image)
    report('five normalized central quartics and every commutator verified')

    def multiply(position, left, right, degree, color):
        result = sp.zeros(len(basis[position, degree, color]), 1)
        for u, coefficient in left.items():
            for v, other in right.items():
                result += coefficient*other*image(position, u+v)
        return result

    products = []
    for i, j in combinations_with_replacement(range(5), 2):
        color = centers[i][0] ^ centers[j][0]
        vector = sp.Matrix.vstack(*[
            multiply(position, centers[i][1][position],
                     centers[j][1][position], 8, color)
            for position in range(4)])
        products.append((i, j, color, vector))
    central_relations, product_ranks = [], []
    for color in (0, 1):
        selected = [entry for entry in products if entry[2] == color]
        matrix = sp.Matrix.hstack(*[entry[3] for entry in selected])
        kernel = matrix.to_DM().nullspace().to_Matrix()
        rank = matrix.to_DM().rank()
        assert (rank, kernel.rows) == ((8, 1) if color == 0 else (6, 0))
        assert (matrix*kernel.T).is_zero_matrix
        product_ranks.append({'color': color, 'monomials': len(selected),
                              'rank': rank})
        for row in kernel.tolist():
            denominator = sp.ilcm(*(entry.q for entry in row))
            integers = [int(entry*denominator) for entry in row]
            divisor = reduce(gcd, integers)
            integers = [entry//divisor for entry in integers]
            quadratic_form = sp.zeros(5)
            for (i, j, _, _), coefficient in zip(selected, integers):
                quadratic_form[i, j] = quadratic_form[j, i] = (
                    coefficient if i == j else sp.Rational(coefficient, 2))
            assert quadratic_form.to_DM().rank() == 5
            central_relations.append({
                'color': color,
                'monomials': [[entry[0], entry[1]] for entry in selected],
                'primitive_integer_coefficients': integers,
                'quadratic_form_rank': 5})
    report('Sym^2 of the quartic center has rank 14 and one rank-five quadratic relation')

    corner_records = []
    for position in range(4):
        quotient_words, projections_eight = [], {}
        dimensions_four, dimensions_eight = [], []
        for color in range(4):
            central_vectors = [multiply(position, positions[position],
                                        {(): sp.Integer(1)}, 4, color)
                               for center_color, positions in centers
                               if center_color == color]
            free_four, _ = quotient_projection(
                central_vectors, len(basis[position, 4, color]))
            quotient_words.extend(basis[position, 4, color][i] for i in free_four)
            # Centrality moves each degree-four generator to the beginning.
            # Hence these vectors span the full degree-eight ideal component.
            ideal_vectors = [multiply(position, positions[position],
                                      {word: sp.Integer(1)}, 8, color)
                             for center_color, positions in centers
                             for word in basis[position, 4, color ^ center_color]]
            free_eight, projection = quotient_projection(
                ideal_vectors, len(basis[position, 8, color]))
            projections_eight[color] = projection
            dimensions_four.append(len(free_four))
            dimensions_eight.append(len(free_eight))
        assert dimensions_four == [6, 8, 8, 8]
        assert dimensions_eight == [1, 0, 0, 0]
        entries = []
        for u in quotient_words:
            row = []
            for v in quotient_words:
                color = boundary.color(u) ^ boundary.color(v)
                value = projections_eight[color]*image(position, u+v)
                row.append(value[0] if value.rows else sp.Integer(0))
            entries.append(row)
        pairing = sp.Matrix(entries)
        assert pairing.shape == (30, 30)
        assert pairing == pairing.T and pairing.to_DM().rank() == 30
        corner_records.append({'position': position,
                               'quotient_degree_four_by_color': dimensions_four,
                               'quotient_degree_eight_by_color': dimensions_eight,
                               'pairing_rank': 30, 'symmetric': True})
        report(f'corner {position}: quotient dimensions 30,1; symmetric nonsingular pairing')

    certificate = {
        'parameter': 2, 'field': 'QQ', 'A_dimensions_through_eight': dimensions,
        'central_basis_normalization': normalizations,
        'central_product_ranks': product_ranks,
        'central_quadratic_relations': central_relations,
        'four_step_corner_pairings': corner_records,
        'scope': 'Exact fixed-point structure. No assertion of a global Clifford presentation or AS regularity from center finiteness alone.'}
    canonical = json.dumps(certificate, sort_keys=True, separators=(',', ':'))
    digest = hashlib.sha256(canonical.encode()).hexdigest()
    if args.certificate_json:
        args.certificate_json.parent.mkdir(parents=True, exist_ok=True)
        args.certificate_json.write_text(json.dumps(certificate, indent=2)+'\n')
    report(f'PASS SHA256 {digest}')


if __name__ == '__main__':
    main()
