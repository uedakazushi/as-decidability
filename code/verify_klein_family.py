#!/usr/bin/env python3
"""Exact rational-function certificate for a nonconstant Klein family.

as-decidability, 2026-12-10 / v0.9.
Only S[0,0]=u varies in the v0.8 indexed Klein input.  All computations
are over QQ(u) or QQ; no floating point or generic-AS theorem is used.
The output contains five central quartic basis sections and four sections
specializing exactly to the old primitive integer central forms at u=2.
The paper supplies the openness argument and the previous point certificate
supplies AS regularity and minimal period four at that specialization.

Dependencies: the adjacent verify_indexed_klein_certificate.py, SymPy,
and NumPy through that module.  Optional JSON is reproducible output.
"""

import argparse
import hashlib
import json
from functools import reduce
from itertools import product
from math import gcd
from pathlib import Path
from time import perf_counter

import sympy as sp
import verify_indexed_klein_certificate as point


def family_input(parameter):
    """Return W(u), its four quadratic relation bases, and S'(u)."""
    u = sp.Matrix([[1, 2], [3, 5]])
    v = sp.Matrix([[2, 3], [5, 7]])
    s = sp.Matrix([[parameter, 1], [5, 3]])
    second = sp.Matrix([[sp.Rational(123, 196), 1],
                        [5, (1065*parameter-795)/(159*parameter-142)]])
    x, y = point.cross_blocks(u, v)
    # other_completion has an internal symbol t; a Dummy prevents capture.
    temporary = sp.Dummy('family_parameter')
    completed = point.other_completion(s.subs(parameter, temporary), x, y)
    assert (completed.subs(temporary, parameter)-second).applyfunc(sp.cancel).is_zero_matrix

    def thick(block):
        return block.row_join(x).col_join(y.row_join(y*block.inv()*x)).applyfunc(sp.cancel)

    blocks = [thick(s), thick(second).T]

    def thin(i, j):
        return u[i, j-2] if i < 2 else v[i-2, j]

    def value(i, j, k, l):
        if i ^ j ^ k ^ l:
            return sp.Integer(0)
        h = i ^ j
        return blocks[h][i, k] if h < 2 else thin(i, j)*thin(k, l ^ 1)

    w = sp.Matrix(16, 16, lambda i, j: value(i//4, i % 4, j//4, j % 4))
    assert w.to_DM().rank() == 6
    assert all(sp.cancel(value(i, j, k, l)-value(k, j, i, l)) == 0
               for i, j, k, l in product(range(4), repeat=4))
    relations = [[(h, [sp.cancel(c) for c in row]) for h, row in part]
                 for part in point.relations_from_gram(w)]
    return w, relations, second


def commuting_matrix(basis, image, color):
    dimensions = [len(basis[p, 4, color]) for p in range(4)]
    offsets = [sum(dimensions[:p]) for p in range(5)]
    rows = []
    for p, letter in product(range(4), repeat=2):
        following = (p+1) % 4
        left = sp.Matrix.hstack(*(image(p, word+(letter,)) for word in basis[p, 4, color]))
        right = sp.Matrix.hstack(*(image(p, (letter,)+word) for word in basis[following, 4, color]))
        block = sp.zeros(left.rows, offsets[-1])
        block[:, offsets[p]:offsets[p+1]] = left
        block[:, offsets[following]:offsets[following+1]] = -right
        rows.append(block)
    return sp.Matrix.vstack(*rows)


def normalized_kernel(matrix, parameter):
    domain_matrix = matrix.to_DM()
    raw = domain_matrix.nullspace().to_Matrix().T
    if raw.cols == 0:
        return raw, []
    pivots = [max(i for i in range(raw.rows)
                  if raw[i, j] and all(raw[i, k] == 0 for k in range(raw.cols) if k != j))
              for j in range(raw.cols)]
    basis = sp.Matrix(raw.rows, raw.cols,
                      lambda i, j: sp.cancel(raw[i, j]/raw[pivots[j], j]))
    assert basis[pivots, :] == sp.eye(raw.cols)
    at_two = basis.subs(parameter, 2)
    assert not at_two.has(sp.zoo, sp.nan, sp.oo, sp.Float)
    assert at_two.rank() == basis.cols
    field = sp.QQ.frac_field(parameter)
    # Independent exact substitution into every commutator equation.
    product_matrix = domain_matrix.convert_to(field) * basis.to_DM().convert_to(field)
    assert product_matrix.is_zero_matrix
    return basis, pivots


def primitive_scale(vector):
    denominator = sp.ilcm(*(entry.q for entry in vector))
    divisor = reduce(gcd, (int(entry*denominator) for entry in vector))
    return sp.Rational(denominator, divisor)


def word_sections(basis, color, vector, integer=False):
    result, offset = [], 0
    for p in range(4):
        words = basis[p, 4, color]
        result.append([{'word': list(word),
                        'coefficient': int(vector[offset+j]) if integer else str(vector[offset+j])}
                       for j, word in enumerate(words) if vector[offset+j]])
        offset += len(words)
    return result


def tangent_certificate(w, parameter):
    indices = list(product(range(4), repeat=4))
    addresses = {ix: i for i, ix in enumerate(indices)}
    at_two = sp.Matrix([entry.subs(parameter, 2) for entry in w])
    derivative = sp.Matrix([sp.diff(entry, parameter).subs(parameter, 2) for entry in w])
    columns = []
    for position in range(4):
        for j, k in product(range(4), repeat=2):
            values = []
            for ix in indices:
                changed = list(ix)
                changed[position] = k
                values.append(at_two[addresses[tuple(changed)]] if ix[position] == j else 0)
            columns.append(sp.Matrix(values))
    orbit = sp.Matrix.hstack(*columns)
    ranks = [orbit.to_DM().rank(), orbit.row_join(derivative).to_DM().rank()]
    character_ranks = []
    for color in range(4):
        rows = [i for i, ix in enumerate(indices) if ix[0] ^ ix[1] ^ ix[2] ^ ix[3] == color]
        cols = [16*p+4*j+k for p in range(4) for j, k in product(range(4), repeat=2)
                if j ^ k == color]
        character_ranks.append(orbit.extract(rows, cols).to_DM().rank())
    conormal = sp.zeros(1, 256)
    for ix, sign in [((0, 0, 0, 0), 1), ((1, 1, 1, 1), 1),
                     ((0, 1, 0, 1), -1), ((1, 0, 1, 0), -1)]:
        address = addresses[ix]
        conormal[address] = sign/at_two[address]
    assert (conormal*orbit).is_zero_matrix
    transverse_value = (conormal*derivative)[0]
    assert ranks == [61, 62]
    assert character_ranks == [13, 16, 16, 16]
    assert transverse_value == sp.Rational(9487, 15664)
    return {'orbit_rank': ranks[0], 'rank_with_derivative': ranks[1],
            'character_ranks': character_ranks,
            'conormal_derivative': str(transverse_value),
            'scope': 'The differential is conormal at u=2; no full-GL invariant claim for the four-coordinate ratio.'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--certificate-json', type=Path)
    args = parser.parse_args()
    parameter = sp.Symbol('u')
    started = perf_counter()

    def report(message):
        print(f'{perf_counter()-started:.2f}s: {message}', flush=True)

    w, relations, second = family_input(parameter)
    report('rational-function Klein input verified')
    basis, image = point.paths(relations, 5)
    dimensions = [[sum(len(basis[p, n, h]) for h in range(4)) for n in range(6)] for p in range(4)]
    assert dimensions == [[1, 4, 10, 20, 35, 56]]*4
    report('complete relation quotients through degree 5 verified')

    at_two_relations = [[(h, [c.subs(parameter, 2) for c in row]) for h, row in part]
                       for part in relations]
    point_basis, point_image = point.paths(at_two_relations, 5)
    assert point_basis == basis
    central_bases, sections, specialized, central_dimensions = [], [], [], []
    all_section_entries = []
    for color in range(4):
        report(f'computing central quartic kernel of color {color}')
        matrix = commuting_matrix(basis, image, color)
        kernel, free_rows = normalized_kernel(matrix, parameter)
        central_dimensions.append(kernel.cols)
        old_kernel = point.commuting_space(point_basis, point_image, color, 0)
        assert old_kernel.cols == kernel.cols
        central_bases.append({'color': color, 'dimension': kernel.cols,
                              'free_rows': free_rows,
                              'basis': [word_sections(basis, color, kernel[:, j]) for j in range(kernel.cols)]})
        if not kernel.cols:
            continue
        transition = old_kernel[free_rows, :]
        assert kernel.subs(parameter, 2)*transition == old_kernel
        choices = [[1, 3, 5], [2, 7, 11]] if color == 0 else [[1, 0], [0, 1]]
        for coefficients in choices:
            old_vector = old_kernel*sp.Matrix(coefficients)
            scale = primitive_scale(old_vector)
            vector = (kernel*transition*sp.Matrix(coefficients)*scale).applyfunc(sp.cancel)
            assert vector.subs(parameter, 2) == old_vector*scale
            assert not vector.has(sp.Float)
            sections.append({'color': color, 'positions': word_sections(basis, color, vector)})
            specialized.append({'color': color,
                                'positions': word_sections(basis, color, old_vector*scale, integer=True)})
            all_section_entries.extend(entry for entry in vector if entry)
        report(f'center color {color}: dimension {kernel.cols}, regular specialization at 2')
    assert central_dimensions == [3, 2, 0, 0] and len(sections) == 4

    dual = point.quadratic_dual(relations)
    dual_basis, dual_image = point.paths(dual, 5)
    dual_dimensions = [[sum(len(dual_basis[p, n, h]) for h in range(4)) for n in range(6)] for p in range(4)]
    assert dual_dimensions == [[1, 4, 6, 4, 1, 0]]*4
    frobenius_ranks = point.frobenius_ranks(dual_basis, dual_image)
    report('quadratic dual and all Frobenius pairings verified over QQ(u)')

    factors = {sp.expand(factor) for entry in all_section_entries
               for factor, exponent in sp.factor_list(sp.denom(entry), parameter)[1]}
    assert all(factor.subs(parameter, 2) != 0 for factor in factors)
    maximum_numerator_degree = max(int(sp.degree(sp.numer(entry), parameter)) for entry in all_section_entries)
    maximum_denominator_degree = max(int(sp.degree(sp.denom(entry), parameter)) for entry in all_section_entries)
    assert maximum_numerator_degree <= 7 and maximum_denominator_degree <= 7
    tangent = tangent_certificate(w, parameter)
    report('orbit tangent rank and explicit conormal derivative verified')
    specialized_hash = hashlib.sha256(json.dumps(specialized, sort_keys=True, separators=(',', ':')).encode()).hexdigest()
    assert specialized_hash == 'ffbec71a3548c6b83f0769950c4eed8e655c03ffc2ef532e09d89db7e173eb33'
    certificate = {
        'parameter': 'u', 'specialization': 2,
        'S_prime': [[str(c) for c in second.row(i)] for i in range(2)],
        'quadratic_relations': [[{'color': h, 'coefficients': [str(c) for c in row]} for h, row in part]
                                for part in relations],
        'dimensions_A_through_5': dimensions, 'central_dimensions': central_dimensions,
        'central_bases': central_bases, 'central_sections': sections,
        'specialized_primitive_centers': specialized, 'specialized_centers_sha256': specialized_hash,
        'section_denominator_factors': sorted(map(str, factors)),
        'section_coefficient_degree_bounds': [maximum_numerator_degree, maximum_denominator_degree],
        'dual_dimensions': dual_dimensions, 'frobenius_ranks': frobenius_ranks,
        'tangent': tangent,
        'scope': 'Finite QQ(u) and QQ identities. The nonempty open AS family and minimal period use the paper and the independently certified point u=2.'}
    canonical = json.dumps(certificate, sort_keys=True, separators=(',', ':'))
    digest = hashlib.sha256(canonical.encode()).hexdigest()
    if args.certificate_json:
        args.certificate_json.parent.mkdir(parents=True, exist_ok=True)
        args.certificate_json.write_text(json.dumps(certificate, indent=2, sort_keys=True)+'\n')
    print(json.dumps({'status': 'PASS', 'sympy': sp.__version__,
                      'central_dimensions': central_dimensions,
                      'dual_dimensions': dual_dimensions[0],
                      'section_coefficient_degree_bounds': [maximum_numerator_degree, maximum_denominator_degree],
                      'section_denominator_factor_count': len(factors),
                      'specialized_centers_sha256': specialized_hash,
                      'tangent': tangent, 'certificate_sha256': digest}, indent=2))


if __name__ == '__main__':
    main()
