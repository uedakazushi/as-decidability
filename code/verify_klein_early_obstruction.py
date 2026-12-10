#!/usr/bin/env python3
"""Exact first Koszul obstruction at the fifth Klein boundary point.

The default calculation reaches degree six, including the nonzero third
Koszul homology used for the central-depth obstruction.  --maximum 7
also regenerates the longer finite table.  Hilbert and Koszul calculations
are over QQ.  A separate exact first-jet calculation over F_1009 certifies
simple local torsion in degree four.  No complete Hilbert series or
all-degree resolution is inferred.
"""

import argparse
from functools import cache
import hashlib
from itertools import product
import json
from pathlib import Path
from time import perf_counter

import numpy as np
import sympy as sp
import verify_klein_boundary as boundary
import verify_klein_first_order as first


PARAMETER = sp.Rational(36107, 31164)
A_PROFILE = [1, 4, 10, 20, 36, 68, 132, 260]
H2 = {4: 1, 5: 8, 6: 16, 7: 32}
H3 = {6: 10, 7: 16}


def first_order_certificate(prime=1009):
    """Use unit pivots through degree three and test the degree-four normal map."""
    relations = first.first_order_relations(PARAMETER, prime)
    bases = {(p, 0, h): [()] if h == 0 else []
             for p, h in product(range(4), repeat=2)}
    prepend = {}

    @cache
    def image(p, word):
        if not word:
            return np.ones(1, dtype=np.int64), np.zeros(1, dtype=np.int64)
        q0, q1 = prepend[p, len(word), boundary.color(word), word[0]]
        v0, v1 = image((p+1) % 4, word[1:])
        return q0 @ v0 % prime, (q0 @ v1+q1 @ v0) % prime

    all_dimensions, blocks = [], []
    for n in range(1, 5):
        dimensions = [0]*4
        for p, h in product(range(4), repeat=2):
            words = [(i,)+word for i in range(4)
                     for word in bases[(p+1) % 4, n-1, h ^ i]]
            offsets = [sum(word[0] < i for word in words) for i in range(5)]
            rows0, rows1 = [], []
            if n >= 2:
                for g, relation0, relation1 in relations[p]:
                    for tail in bases[(p+2) % 4, n-2, g ^ h]:
                        v0 = np.zeros(len(words), dtype=np.int64)
                        v1 = v0.copy()
                        for index in range(16):
                            c0, c1 = int(relation0[index]), int(relation1[index])
                            if not (c0 or c1):
                                continue
                            i, j = divmod(index, 4)
                            s0, s1 = image((p+1) % 4, (j,)+tail)
                            v0[offsets[i]:offsets[i+1]] += c0*s0
                            v1[offsets[i]:offsets[i+1]] += c0*s1+c1*s0
                        rows0.append(v0 % prime)
                        rows1.append(v1 % prime)
            free, q0, q1, residual, rank = first.quotient_first_order(
                rows0, rows1, len(words), prime)
            bases[p, n, h] = [words[j] for j in free]
            dimensions[p] += len(free)
            if n < 4:
                assert not np.any(residual), (p, n, h)
                for i in range(4):
                    prepend[p, n, h, i] = (q0[:, offsets[i]:offsets[i+1]],
                                           q1[:, offsets[i]:offsets[i+1]])
            else:
                witness = (first.rank_witness(residual, prime)
                           if np.any(residual) else {'rank': 0})
                assert witness['rank'] == (1 if h == 0 else 0)
                blocks.append({
                    'start': p, 'color': h, 'rows': len(rows0),
                    'columns': len(words), 'special_rank': rank,
                    'cokernel_dimension': len(free),
                    'first_normal_map': witness,
                    'residual_matrix': residual.tolist()})
        assert dimensions == [[4, 10, 20, 36][n-1]]*4
        all_dimensions.append(dimensions)
    summaries = []
    for p in range(4):
        part = [block for block in blocks if block['start'] == p]
        summary = {
            'start': p, 'source_dimension': sum(block['rows'] for block in part),
            'target_dimension': sum(block['columns'] for block in part),
            'special_rank': sum(block['special_rank'] for block in part),
            'cokernel_dimension': sum(block['cokernel_dimension'] for block in part),
            'normal_ranks_by_color': [block['first_normal_map']['rank'] for block in part]}
        assert [summary[key] for key in ['source_dimension', 'target_dimension',
                                        'special_rank', 'cokernel_dimension']] == [60, 80, 44, 36]
        assert summary['normal_ranks_by_color'] == [1, 0, 0, 0]
        summaries.append(summary)
    return {
        'coefficient_ring': f'F_{prime}[epsilon]/(epsilon^2)',
        'parameter': str(PARAMETER), 'prime': prime,
        'parameter_modp': boundary.point.residue(PARAMETER, prime),
        'degree_dimensions': all_dimensions, 'summaries': summaries,
        'degree_four_blocks': blocks,
        'scope': 'Exact first jets. Lifting to QQ[t]_(t-t_star) uses the independent QQ fiber dimensions and the generic AS dimensions proved in the paper.'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--maximum', type=int, choices=[6, 7], default=6)
    parser.add_argument('--certificate-json', type=Path)
    args = parser.parse_args()
    started = perf_counter()

    _, relations = boundary.input_at(PARAMETER)
    basis, image = boundary.point.paths(relations, args.maximum)
    dimensions = boundary.dimensions(basis, args.maximum)
    assert dimensions == [A_PROFILE[:args.maximum+1]]*4
    dual_basis, dual_image = boundary.point.paths(
        boundary.point.quadratic_dual(relations), 5)
    dual_dimensions = boundary.dimensions(dual_basis, 5)
    assert dual_dimensions == [[1, 4, 6, 4, 1, 0]]*4
    frobenius = boundary.point.frobenius_ranks(dual_basis, dual_image)
    centre_dimensions = [boundary.point.commuting_space(basis, image, h, 0).cols
                         for h in range(4)]
    assert centre_dimensions == [2, 2, 0, 0]

    a_records = boundary.koszul_components(
        basis, image, dual_basis, dual_image, args.maximum, 4)
    e_records = boundary.koszul_components(
        dual_basis, dual_image, basis, image, args.maximum, args.maximum)
    for record in a_records:
        n = record['internal_degree']
        expected = [0, 0, H2.get(n, 0), H3.get(n, 0), 0]
        assert all(component['homology'] == expected
                   for component in record['components'])
    for record in e_records:
        n = record['internal_degree']
        expected = [0]*(args.maximum+1)
        if n >= 4:
            expected[n-2] = H2[n]
        if n >= 6:
            expected[n-3] = H3[n]
        assert all(component['homology'] == expected
                   for component in record['components'])

    first_order = first_order_certificate()
    certificate = {
        'parameter': str(PARAMETER), 'coefficient_field': 'QQ',
        'maximum_internal_degree': args.maximum,
        'A_dimensions': dimensions, 'E_dimensions': dual_dimensions,
        'Frobenius_ranks': frobenius,
        'central_quartic_dimensions_by_character': centre_dimensions,
        'Koszul_A': a_records, 'Koszul_E': e_records,
        'first_order': first_order,
        'scope': 'Exact finite Hilbert and Koszul data. The first Tor groups, '
                 'central-depth consequence, DVR torsion and local bar model, and comparison with the late '
                 'boundary fibers use the proofs in the paper.'}
    canonical = json.dumps(certificate, sort_keys=True, separators=(',', ':'))
    digest = hashlib.sha256(canonical.encode()).hexdigest()
    if args.certificate_json:
        args.certificate_json.parent.mkdir(parents=True, exist_ok=True)
        args.certificate_json.write_text(
            json.dumps(certificate, indent=2, sort_keys=True)+'\n')
    print(json.dumps({'status': 'PASS', 'seconds': round(perf_counter()-started, 3),
                      'maximum_internal_degree': args.maximum,
                      'A_dimensions': dimensions[0],
                      'dual_dimensions': dual_dimensions[0],
                      'central_dimensions': centre_dimensions,
                      'first_order_normal_ranks': [
                          sum(part['normal_ranks_by_color'])
                          for part in first_order['summaries']],
                      'first_obstruction': {'internal_degree': 4,
                                            'homological_degree': 2,
                                            'dimension_at_each_vertex': 1},
                      'certificate_sha256': digest}, indent=2))


if __name__ == '__main__':
    main()
