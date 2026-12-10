#!/usr/bin/env python3
"""Exact degree-seven cycles and their first right action (v0.11).

2026-12-10.  Regenerate six integral representatives of H_2(K(A))_7 at
t=1/2, their Klein character decomposition, and the surjection of rank
17 from their 24 right-linear multiples to H_2(K(A))_8.  The seven
independent right-linear relations are included in the certificate.
Also verify both Koszul complexes through degree seven at the other
three bad rational fibers, and the reversal pairing between the two
Koszul complexes at t=1/2.  Every quotient, cycle, and action is over
QQ; all finite path bases are recomputed from the specialized tensor.

No checkpoint or generic rank assumption is used.  The additional Tor
conclusions require the minimal-resolution argument given in the paper;
the certificate itself records Koszul homology and right multiplication.
Dependencies: SymPy and NumPy, through verify_klein_boundary.
"""
import argparse
from pathlib import Path
from functools import cache, reduce
import hashlib
import json
from math import gcd
from time import perf_counter

import sympy as sp

import verify_klein_boundary as boundary

color = boundary.color
component_words = boundary.component_words
started = perf_counter()


def report(s):
    print(f'{perf_counter()-started:.2f}s: {s}', flush=True)


def rank(matrix):
    return matrix.to_DM().convert_to(sp.QQ).rank()


def row_reduce(matrix):
    reduced, pivots = matrix.to_DM().convert_to(sp.QQ).rref()
    return reduced.to_Matrix(), pivots


def primitive(column):
    nonzero = [a for a in column if a]
    if not nonzero:
        return column
    denominator = sp.ilcm(1, *(a.q for a in nonzero))
    integers = [int(a*denominator) for a in nonzero]
    common = reduce(gcd, integers)
    scale = sp.Rational(denominator, common)
    if integers[0] < 0:
        scale = -scale
    return column * scale


class Koszul:
    def __init__(self, algebra_basis, algebra_image, dual_basis, dual_image, length):
        self.ab, self.ai = algebra_basis, algebra_image
        self.eb, self.ei = dual_basis, dual_image
        self.length = length

    @cache
    def structure(self, p, r, source):
        choices = []
        source_color = color(source)
        source_index = self.eb[p, r, source_color].index(source)
        for target in component_words(self.eb, p, r-1):
            letter = color(target) ^ source_color
            coefficient = self.ei(p, target+(letter,))[source_index]
            if coefficient:
                choices.append((target, letter, coefficient))
        return choices

    @cache
    def terms(self, p, n, r, h):
        return [(e, a) for e in component_words(self.eb, p, r)
                for a in component_words(self.ab, p+r, n-r)
                if color(e) ^ color(a) == h]

    @cache
    def indices(self, p, n, r, h):
        return {pair: i for i, pair in enumerate(self.terms(p, n, r, h))}

    @cache
    def differential(self, p, n, r, h):
        target_terms = self.terms(p, n, r-1, h)
        source_terms = self.terms(p, n, r, h)
        target_indices = self.indices(p, n, r-1, h)
        entries = {}
        for j, (source, word) in enumerate(source_terms):
            for target, letter, coefficient in self.structure(p, r, source):
                target_color = color(word) ^ letter
                values = self.ai((p+r-1) % 4, (letter,)+word)
                words = self.ab[(p+r-1) % 4, n-r+1, target_color]
                for target_word, value in zip(words, values):
                    if value:
                        i = target_indices[target, target_word]
                        entries[i, j] = entries.get((i, j), 0)+coefficient*value
        return sp.SparseMatrix(len(target_terms), len(source_terms), entries)

    @cache
    def homology(self, p, n, r, h):
        d, b = self.differential(p, n, r, h), self.differential(p, n, r+1, h)
        assert (d.to_DM()*b.to_DM()).is_zero_matrix
        reduced, pivots = row_reduce(b.T)
        free = [i for i in range(b.rows) if i not in pivots]
        quotient = sp.zeros(len(free), b.rows)
        for j, k in enumerate(free):
            quotient[j, k] = 1
            for l, pivot in enumerate(pivots):
                quotient[j, pivot] = -reduced[l, k]
        assert (quotient*b).is_zero_matrix
        kernel = d.to_DM().convert_to(sp.QQ).nullspace().to_Matrix().T
        quotient_kernel = quotient*kernel
        homology_reduced, homology_pivots = row_reduce(quotient_kernel.T)
        dim = len(homology_pivots)
        cycles = sp.zeros(b.rows, dim)
        for j in range(dim):
            for k, index in enumerate(free):
                cycles[index, j] = homology_reduced[j, k]
            cycles[:, j] = primitive(cycles[:, j])
        assert (d*cycles).is_zero_matrix
        assert rank(b.row_join(cycles)) == len(pivots)+dim
        assert dim == d.cols-rank(d)-rank(b)
        projection = quotient*cycles
        result = {'cycles': cycles, 'quotient': quotient,
                  'pivots': homology_pivots, 'projection': projection,
                  'dimension': dim, 'kernel_dimension': kernel.cols,
                  'boundary_rank': len(pivots), 'differential_rank': rank(d)}
        report(f'H: p={p} n={n} r={r} color={h}: dim={dim}; cycle supports=' +
               str([sum(bool(x) for x in cycles[:, j]) for j in range(dim)]))
        return result

    def coordinates(self, p, n, r, h, vector):
        obj = self.homology(p, n, r, h)
        qv = obj['quotient']*vector
        coeffs = sp.Matrix([qv[pivot]/obj['projection'][pivot, j]
                            for j, pivot in enumerate(obj['pivots'])])
        if not coeffs.rows:
            coeffs = sp.zeros(0, 1)
        assert qv == obj['projection']*coeffs
        return coeffs

    def multiply(self, p, n, r, h, vector, tail):
        new_n, new_h = n+len(tail), h ^ color(tail)
        result = sp.zeros(len(self.terms(p, new_n, r, new_h)), 1)
        indices = self.indices(p, new_n, r, new_h)
        for (e, word), coefficient in zip(self.terms(p, n, r, h), vector):
            if not coefficient:
                continue
            values = self.ai((p+r) % 4, word+tail)
            words = self.ab[(p+r) % 4, new_n-r, color(word) ^ color(tail)]
            for target_word, value in zip(words, values):
                if value:
                    result[indices[e, target_word]] += coefficient*value
        assert (self.differential(p, new_n, r, new_h)*result).is_zero_matrix
        return result


def cycle_record(complex, p, n, r, h):
    obj = complex.homology(p, n, r, h)
    cycles = obj['cycles']
    representatives = []
    for j in range(cycles.cols):
        assert all(c.q == 1 for c in cycles[:, j])
        representative = [{'dual_word': list(e), 'algebra_word': list(a), 'coefficient': str(c)}
                          for (e, a), c in zip(complex.terms(p, n, r, h), cycles[:, j]) if c]
        representatives.append(representative)
    return {'start': p, 'internal_degree': n, 'homological_degree': r,
            'color': h, 'dimension': obj['dimension'],
            'kernel_dimension': obj['kernel_dimension'],
            'boundary_rank': obj['boundary_rank'],
            'differential_rank': obj['differential_rank'],
            'representatives': representatives}


def right_action(complex, p, n, r, degree):
    target_n = n+degree
    target_objects = [complex.homology(p, target_n, r, h) for h in range(4)]
    target_dimensions = [obj['dimension'] for obj in target_objects]
    offsets = [sum(target_dimensions[:h]) for h in range(5)]
    columns, labels = [], []
    for h in range(4):
        cycles = complex.homology(p, n, r, h)['cycles']
        for j in range(cycles.cols):
            for tail in component_words(complex.ab, p+n, degree):
                h_target = h ^ color(tail)
                vector = complex.multiply(p, n, r, h, cycles[:, j], tail)
                coordinates = complex.coordinates(p, target_n, r, h_target, vector)
                column = sp.zeros(offsets[-1], 1)
                for k, value in enumerate(coordinates):
                    column[offsets[h_target]+k] = value
                columns.append(column)
                labels.append({'source_color': h, 'source_index': j, 'right_word': list(tail)})
    matrix = sp.Matrix.hstack(*columns) if columns else sp.zeros(offsets[-1], 0)
    ranks = [rank(matrix[offsets[h]:offsets[h+1], :]) for h in range(4)]
    kernel = matrix.to_DM().convert_to(sp.QQ).nullspace().to_Matrix()
    assert (matrix*kernel.T).is_zero_matrix
    assert rank(kernel) == kernel.rows == matrix.cols-sum(ranks)
    relations = []
    for j in range(kernel.rows):
        row = primitive(kernel[j, :].T)
        relations.append([{'column': k, 'coefficient': str(c)} for k, c in enumerate(row) if c])
    report(f'action p={p}: H{r}_{n} * A{degree} -> H{r}_{target_n}: {matrix.cols} -> {matrix.rows}, rank={sum(ranks)}, color ranks={ranks}')
    return {'start': p, 'source_degree': n, 'right_degree': degree,
            'target_degree': target_n, 'source_dimension': matrix.cols,
            'target_dimensions_by_color': target_dimensions, 'ranks_by_color': ranks,
            'rank': sum(ranks), 'kernel_dimension': matrix.cols-sum(ranks),
            'columns': labels, 'matrix': [[str(c) for c in row] for row in matrix.tolist()],
            'relations': relations}, matrix


def reversal_duality(a, e, p=2, n=7):
    """Exact adjointness induced by i -> 3-i and reversal of each word.

Pair K_r(A) at (p,n) with K_{n-r}(E) at (q,n), q=3-p-n.
For dual-basis elements alpha,beta the pairing is
alpha(rev(epsilon))*beta(rev(word)).
"""
    q = (3-p-n) % 4
    @cache
    def pairing(r, h):
        rows, columns = a.terms(p, n, r, h), e.terms(q, n, n-r, h)
        entries = {}
        for i, (alpha, word) in enumerate(rows):
            a_color, e_color = color(word), color(alpha)
            alpha_index = a.eb[p, r, e_color].index(alpha)
            a_value = a.ai(q, tuple(reversed(word)))
            for j, (beta, epsilon) in enumerate(columns):
                if color(beta) != a_color or color(epsilon) != e_color:
                    continue
                beta_index = a.ab[q, n-r, a_color].index(beta)
                value = a_value[beta_index]*a.ei(p, tuple(reversed(epsilon)))[alpha_index]
                if value:
                    entries[i, j] = value
        matrix = sp.SparseMatrix(len(rows), len(columns), entries)
        assert matrix.rows == matrix.cols == rank(matrix)
        return matrix

    data = []
    for h in range(4):
        for r in range(1, 5):
            lhs = a.differential(p, n, r, h).T.to_DM()*pairing(r-1, h).to_DM()
            rhs = pairing(r, h).to_DM()*e.differential(q, n, n-r+1, h).to_DM()
            assert (lhs-rhs).is_zero_matrix
        ah, eh = a.homology(p, n, 2, h), e.homology(q, n, n-2, h)
        induced = ah['cycles'].T*pairing(2, h)*eh['cycles']
        assert rank(induced) == ah['dimension'] == eh['dimension']
        data.append({'color': h, 'dimension': ah['dimension'],
                     'term_dimensions': [pairing(r, h).rows for r in range(5)],
                     'homology_pairing': [[str(x) for x in row] for row in induced.tolist()]})
    report('reversal pairing: every differential adjoint and both three-dimensional pairings perfect')
    return {'A_start': p, 'E_start': q, 'internal_degree': n,
            'vertex_reversal': 'i -> 3-i', 'adjointness_checks': 16,
            'components': data,
            'dual_cycles': [cycle_record(e, q, n, n-2, h) for h in range(4)]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--certificate-json', type=Path)
    args = parser.parse_args()
    _, relations = boundary.input_at(sp.Rational(1, 2))
    basis, image = boundary.point.paths(relations, 8)
    e_basis, e_image = boundary.point.paths(boundary.point.quadratic_dual(relations), 5)
    assert boundary.dimensions(e_basis, 5) == [[1, 4, 6, 4, 1, 0]]*4
    boundary.point.frobenius_ranks(e_basis, e_image)
    a = Koszul(basis, image, e_basis, e_image, 4)
    e = Koszul(e_basis, e_image, basis, image, 7)
    report('finite path spaces over QQ and Frobenius quadratic dual recomputed')
    records = [cycle_record(a, 2, 7, 2, h) for h in range(4)]
    assert [obj['dimension'] for obj in records] == [0, 3, 0, 3]
    certificate = {'parameter': '1/2', 'cycles_degree_seven': records}
    action8, _ = right_action(a, 2, 7, 2, 1)
    assert action8['source_dimension'] == 24
    assert action8['rank'] == 17 and action8['kernel_dimension'] == 7
    assert action8['target_dimensions_by_color'] == [2, 6, 3, 6]
    assert action8['ranks_by_color'] == [2, 6, 3, 6]
    assert len(action8['relations']) == 7
    certificate['right_action_degree_eight'] = action8
    certificate['target_cycles_degree_eight'] = [cycle_record(a, 2, 8, 2, h) for h in range(4)]
    for part in [relations, boundary.point.quadratic_dual(relations)]:
        for p in range(4):
            original = sp.Matrix([row for _, row in part[p]])
            reversed_rows = sp.Matrix([[row[4*j+i] for i in range(4) for j in range(4)]
                                       for _, row in part[(1-p) % 4]])
            assert rank(original.col_join(reversed_rows)) == original.rows
    certificate['reversal_duality'] = reversal_duality(a, e)
    homology_a = boundary.koszul_components(basis, image, e_basis, e_image, 8, 4)
    homology_e = boundary.koszul_components(e_basis, e_image, basis, image, 7, 7)
    boundary.assert_first_obstruction(homology_a[:7], 2)
    boundary.assert_first_obstruction(homology_e, 5)
    expected_eight = [[0, 0, 2, 0, 0], [0, 0, 0, 7, 0],
                      [0, 0, 17, 0, 0], [0, 0, 2, 0, 0]]
    assert [c['homology'] for c in homology_a[7]['components']] == expected_eight
    certificate['Koszul_A'] = homology_a
    certificate['Koszul_E'] = homology_e
    report('full Koszul homology verified through degree eight for A and seven for E')
    others = []
    for value, defect_start in [(sp.Rational(14, 25), 2),
                                (sp.Rational(4, 3), 0),
                                (sp.Rational(25, 21), 0)]:
        record, _, ab, ai, eb, ei, _ = boundary.rational_probe(value, 7)
        for tag, b, bi, dual, dual_image, length, failure in [
            ('A', ab, ai, eb, ei, 4, 2), ('E', eb, ei, ab, ai, 7, 5)]:
            computed = boundary.koszul_components(b, bi, dual, dual_image, 7, length)
            for part in computed:
                for component in part['components']:
                    expected = [0]*(length+1)
                    if part['internal_degree'] == 7 and component['start'] == defect_start:
                        expected[failure] = 6
                    assert component['homology'] == expected
            record['Koszul_' + tag] = computed
        others.append(record)
        report(f'{value}: both Koszul complexes and their first failures verified')
    certificate['other_bad_fibers'] = others
    certificate['scope'] = ('Exact rational cycles, boundary quotients, right multiplication, '
        'and finite Koszul-complex ranks only.  Combined with the minimal-resolution proof, '
        'these determine all off-diagonal Tor groups in internal degrees at most eight '
        'at t=1/2.  No all-degree resolution or AS regularity is asserted.')
    canonical = json.dumps(certificate, sort_keys=True, separators=(',', ':'))
    digest = hashlib.sha256(canonical.encode()).hexdigest()
    if args.certificate_json:
        args.certificate_json.parent.mkdir(parents=True, exist_ok=True)
        args.certificate_json.write_text(json.dumps(certificate, indent=2, sort_keys=True)+'\n')
    print(json.dumps({'status': 'PASS', 'sympy': sp.__version__,
        'H2_degree_seven_by_color': [0, 3, 0, 3],
        'cycle_support_sizes': [[len(v) for v in r['representatives']] for r in records],
        'right_linear_action_rank': 17, 'right_linear_relations': 7,
        'degree_eight_H2_by_start': [2, 0, 17, 2],
        'degree_eight_H3_by_start': [0, 7, 0, 0],
        'other_parameters': [r['parameter'] for r in others],
        'certificate_sha256': digest}, indent=2))


if __name__ == '__main__':
    main()
