#!/usr/bin/env python3
"""Exact free-corner certificates for five exceptional Klein fibers.

For t = 1/2, 14/25, 4/3, 25/21, 36107/31164 the indicated number field
contains a rank-two point of a relation evaluation matrix.  All projective
charts of its rank-at-most-two locus are checked over QQ.  Explicit arrow
quotients then leave a four-dimensional four-step block with no relations
across block boundaries.  The paper proves the resulting all-degree free
corner, exponential growth, and consequences for the center and Noetherianity.
"""

import argparse
import hashlib
from itertools import combinations
import json
from pathlib import Path
from time import perf_counter

import sympy as sp
import verify_klein_boundary as boundary


def input_data():
    """Return the five explicit rows of the table in kod-free-corner."""
    for numerator, denominator, position, radicand, coordinate, square in [
            (1, 2, 1, 3, 2, sp.Rational(1, 3)),
            (14, 25, 1, 10, 3, sp.Rational(1, 10)),
            (4, 3, 3, 2, 2, sp.Rational(1, 2)),
            (25, 21, 3, 15, 3, sp.Rational(5, 3))]:
        value = sp.Rational(numerator, denominator)
        root = sp.sqrt(radicand)
        if value == sp.Rational(1, 2):
            y = sp.Matrix([1, 0, root/3, 0])
            lower = sp.Matrix([[-root/6, 0], [0, -root/5]])
        elif value == sp.Rational(14, 25):
            y = sp.Matrix([1, 0, 0, root/10])
            lower = sp.Matrix([[0, -root/4], [-root/25, 0]])
        elif value == sp.Rational(4, 3):
            y = sp.Matrix([1, 0, root/2, 0])
            lower = sp.Matrix([[-root/3, 0], [0, -5*root/14]])
        else:
            y = sp.Matrix([1, 0, 0, root/3])
            lower = sp.Matrix([[0, -root/3], [-root/21, 0]])
        line = sp.Matrix.vstack(sp.eye(2), lower)
        yield value, position, radicand, coordinate, square, y, line
    u, v = sp.sqrt(700273), sp.sqrt(29028918)
    y = sp.Matrix([1, u*v/6558909, u/1113, v/13197])
    lower = sp.Matrix([[331*u/125244, v/639], [-25*v/125244, -u/213]])
    line = sp.Matrix.vstack(sp.eye(2), lower)
    yield sp.Rational(36107, 31164), 1, (700273, 29028918), None, None, y, line


def evaluation_matrix(relation_columns, vector):
    """Rows are the six bilinear relations evaluated in their first slot."""
    return sp.Matrix.vstack(*[
        (sp.Matrix(4, 4, relation_columns.col(column)).T*vector).T
        for column in range(6)])


def rank_two_charts(relation_columns, coordinate, square):
    """Verify all four disjoint charts of the full determinantal scheme."""
    variables = sp.symbols('x:4')
    matrix = evaluation_matrix(relation_columns, sp.Matrix(variables))
    minors = set()
    for rows in combinations(range(6), 3):
        for columns in combinations(range(4), 3):
            polynomial = sp.Poly(matrix[list(rows), list(columns)].det(),
                                 *variables, domain=sp.QQ)
            if not polynomial.is_zero:
                minors.add(polynomial.monic().as_expr())
    minors = sorted(minors, key=str)
    charts = []
    for first in range(4):
        substitution = {variables[i]: 0 for i in range(first)}
        substitution[variables[first]] = 1
        specialized = [polynomial.subs(substitution) for polynomial in minors]
        if first == 3:
            assert any(specialized)
            basis = [sp.Integer(1)]
        else:
            basis = list(sp.groebner(specialized, *variables[first+1:],
                                     domain=sp.QQ, order='lex'))
            if first == 0:
                if coordinate is None:
                    expected = [variables[1]-sp.Rational(159, 71)*variables[2]*variables[3],
                                variables[2]**2-sp.Rational(100039, 176967),
                                variables[3]**2-sp.Rational(116582, 699441)]
                else:
                    expected = [variables[i] if i != coordinate
                                else variables[i]**2-square for i in range(1, 4)]
                assert basis == expected
            else:
                assert basis == [sp.Integer(1)]
        charts.append({'first_nonzero_coordinate': first,
                       'groebner_basis': [str(polynomial) for polynomial in basis]})
    return charts


def certificate_at(data):
    value, position, radicand, coordinate, square, y, line = data
    radicands = (radicand,) if isinstance(radicand, int) else radicand
    field = sp.QQ.algebraic_field(*(sp.sqrt(entry) for entry in radicands))
    field_degree = int(field.mod.degree())
    assert field_degree == 2**len(radicands)
    field_name = 'QQ('+','.join(f'sqrt({entry})' for entry in radicands)+')'

    def exact(matrix):
        return matrix.to_DM().convert_to(field)

    _, relations = boundary.input_at(value)
    relation_columns = [sp.Matrix([row for _, row in part]).T for part in relations]
    assert [exact(matrix).rank() for matrix in relation_columns] == [6]*4
    charts = rank_two_charts(relation_columns[position], coordinate, square)
    evaluation = evaluation_matrix(relation_columns[position], y)
    assert exact(evaluation).rank() == 2
    assert exact(evaluation*line).is_zero_matrix
    assert line[:2, :] == sp.eye(2)
    assert y[0] == 1
    if coordinate is not None:
        assert sp.simplify(y[coordinate]**2) == square
    else:
        assert sp.simplify(y[1]-sp.Rational(159, 71)*y[2]*y[3]) == 0
        assert sp.simplify(y[2]**2) == sp.Rational(100039, 176967)
        assert sp.simplify(y[3]**2) == sp.Rational(116582, 699441)

    vertex = (position+1) % 4
    projections = [None]*4
    projections[vertex] = line.T
    projections[(vertex+1) % 4] = sp.eye(4)
    projections[(vertex+2) % 4] = line.T
    projections[(vertex+3) % 4] = y.T
    arrow_dimensions = [exact(matrix).rank() for matrix in projections]
    assert [arrow_dimensions[(vertex+i) % 4] for i in range(4)] == [2, 4, 2, 1]
    images = [exact(sp.kronecker_product(projections[i], projections[(i+1) % 4])
                    *relation_columns[i]).to_Matrix() for i in range(4)]
    ranks = [exact(matrix).rank() for matrix in images]
    assert [ranks[(vertex+i) % 4] for i in range(4)] == [4, 4, 0, 0]
    assert exact(images[(vertex+2) % 4]).is_zero_matrix
    assert exact(images[(vertex+3) % 4]).is_zero_matrix
    block_relations = sp.Matrix.hstack(
        sp.kronecker_product(images[vertex], sp.eye(2)),
        sp.kronecker_product(sp.eye(2), images[(vertex+1) % 4]))
    assert block_relations.shape == (16, 24)
    assert exact(block_relations).rank() == 12
    _, pivots = exact(block_relations.T).rref()
    free = [i for i in range(16) if i not in pivots]
    generators = [[i//8, (i//2) % 4, i % 2, 0] for i in free]
    assert generators == [[1, 2, 0, 0], [1, 2, 1, 0],
                          [1, 3, 0, 0], [1, 3, 1, 0]]
    return {
        'parameter': str(value), 'coefficient_field': field_name,
        'coefficient_field_degree': field_degree,
        'rank_two_relation_position': position, 'corner_vertex': vertex,
        'geometric_rank_two_point_count': field_degree,
        'rank_at_most_two_charts_QQ': charts,
        'point': [str(entry) for entry in y],
        'line_columns': [[str(entry) for entry in line.row(i)] for i in range(4)],
        'arrow_dimensions': arrow_dimensions, 'projected_relation_ranks': ranks,
        'projected_relations': [[[str(entry) for entry in matrix.row(i)]
                                for i in range(matrix.rows)] for matrix in images],
        'block_relation_matrix_shape': list(block_relations.shape),
        'block_relation_rank': 12, 'block_quotient_dimension': 4,
        'four_step_generator_words': generators}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--certificate-json', type=Path)
    args = parser.parse_args()
    started = perf_counter()
    records = [certificate_at(data) for data in input_data()]
    certificate = {
        'fibers': records,
        'scope': 'Exact finite quotient data and all charts of the indicated rank-at-most-two schemes. The all-degree free tensor algebra, exponential growth, center statements, and failure of left and right Noetherianity follow from the common block-ideal proof in the paper.'}
    canonical = json.dumps(certificate, sort_keys=True, separators=(',', ':'))
    digest = hashlib.sha256(canonical.encode()).hexdigest()
    if args.certificate_json:
        args.certificate_json.parent.mkdir(parents=True, exist_ok=True)
        args.certificate_json.write_text(json.dumps(certificate, indent=2, sort_keys=True)+'\n')
    print(json.dumps({
        'status': 'PASS', 'seconds': round(perf_counter()-started, 3),
        'fibers': [{key: record[key] for key in [
            'parameter', 'corner_vertex', 'projected_relation_ranks',
            'block_relation_rank', 'four_step_generator_words']} for record in records],
        'certificate_sha256': digest}, indent=2))


if __name__ == '__main__':
    main()
