#!/usr/bin/env python3
"""Exact finite inputs for balanced genus-one curve certificates.

The fourfold-line calculation checks every quadratic critical overlap over
QQ[a_0,a_1], not a sample of numerical parameters. Scheme-theoretic graph
checks reuse verify_geometric_incidence.py. A line-plus-twisted-cubic example
separates exact graph recognition from componentwise degree balance and
from the stronger degree-four span test. Alternating its two polarizations
gives a non-Koszul section algebra: its quadratic dual surjects onto the
free two-arrow Z-algebra. Exact tensor-space ranks also detect the defect
in internal degree four.

The arbitrary-curve Fourier--Mukai argument and the effective family
stratification are paper proofs, not algorithms implemented here.

as-decidability, 2026-12-11 / v0.25.
"""

import argparse
from collections import defaultdict
from functools import lru_cache
import hashlib
from itertools import combinations, product
import json
from pathlib import Path
from time import perf_counter

import sympy as sp

from verify_geometric_incidence import X, graph_projection_certificate


def fourfold_relations(difference):
    """Order w,z,x,y; zw = wz - difference*xy."""
    rows = []
    for i, j in combinations(range(4), 2):
        row = [0]*16
        row[4*i+j], row[4*j+i] = 1, -1
        if (i, j) == (0, 1):
            row[4*2+3] = -difference
        rows.append(row)
    for i in (2, 3):
        row = [0]*16
        row[5*i] = 1
        rows.append(row)
    return sp.Matrix(rows)


def fourfold_critical_overlaps():
    a = sp.symbols('a0:2')

    def reducible(pair):
        return pair[0] > pair[1] or pair in ((2, 2), (3, 3))

    def one_step(word, pos):
        pair = word[pos:pos+2]
        assert reducible(pair)
        if pair in ((2, 2), (3, 3)):
            return {}
        swapped = word[:pos]+(pair[1], pair[0])+word[pos+2:]
        answer = {swapped: sp.Integer(1)}
        if pair == (1, 0):
            answer[word[:pos]+(2, 3)+word[pos+2:]] = -a[pos]
        return answer

    @lru_cache(None)
    def normal_form(word):
        for pos in range(len(word)-1):
            if reducible(word[pos:pos+2]):
                return tuple(sorted(expand(one_step(word, pos)).items()))
        return ((word, sp.Integer(1)),)

    def expand(polynomial):
        answer = defaultdict(lambda: sp.Integer(0))
        for word, coefficient in polynomial.items():
            for reduced, scalar in normal_form(word):
                answer[reduced] += coefficient*scalar
        return {word: sp.expand(c) for word, c in answer.items() if sp.expand(c) != 0}

    critical = []
    for word in product(range(4), repeat=3):
        if reducible(word[:2]) and reducible(word[1:]):
            left, right = expand(one_step(word, 0)), expand(one_step(word, 1))
            assert left == right, (word, left, right)
            critical.append(''.join('wzxy'[i] for i in word))
    return {'coefficient_ring': 'QQ[a0,a1]',
            'independent_adjacent_differences': True,
            'critical_words': critical,
            'number_of_critical_overlaps': len(critical),
            'all_residuals_zero': True,
            'termination_measure': 'lexicographic (weight w=z=1,x=y=0, inversion number)'}


def two_component_relations(left, left_degrees, right, right_degrees):
    """Nodes at 0 and infinity, endpoint gluing equal to one."""
    u, v = sp.symbols('u v')
    du, dv = [a+b for a, b in zip(left_degrees, right_degrees)]
    columns = []
    for f0, f1 in left:
        for g0, g1 in right:
            p, q = sp.Poly(f0*g0, u), sp.Poly(f1*g1, v)
            assert p.nth(0) == q.nth(0) and p.nth(du) == q.nth(dv)
            columns.append([p.nth(0), p.nth(du)]
                           + [p.nth(j) for j in range(1, du)]
                           + [q.nth(j) for j in range(1, dv)])
    multiplication = sp.Matrix(8, 16, lambda i, j: columns[j][i])
    assert multiplication.rank() == 8
    relations = sp.Matrix.hstack(*multiplication.nullspace()).T
    return multiplication, relations


def nodal_section_dimension(degrees, infinity_gluing=1):
    """Two P1s glued at 0,infinity; negative degree has no sections."""
    sizes = [max(0, d+1) for d in degrees]
    matrix = sp.zeros(2, sum(sizes))
    offset = 0
    for side, (degree, size) in enumerate(zip(degrees, sizes)):
        if size:
            matrix[0, offset] = 1 if side == 0 else -1
            matrix[1, offset+degree] = 1 if side == 0 else -infinity_gluing
        offset += size
    return sum(sizes)-matrix.rank()


def quadratic_tensor_dimensions(relations_by_position, max_degree=4):
    """Dimensions of tensor quotients by all positioned quadratic relations."""
    assert relations_by_position and max_degree >= 2
    assert all(relation.cols == 16 for relation in relations_by_position)
    dimensions = [1, 4]
    ranks = []
    for degree in range(2, max_degree+1):
        insertions = [sp.kronecker_product(
            sp.eye(4**position),
            relations_by_position[position % len(relations_by_position)],
            sp.eye(4**(degree-position-2)))
            for position in range(degree-1)]
        matrix = sp.Matrix.vstack(*insertions)
        rank = int(matrix.to_DM().convert_to(sp.QQ).rank())
        dimension = 4**degree-rank
        dimensions.append(dimension)
        ranks.append({'internal_degree': degree,
                      'tensor_dimension': 4**degree,
                      'number_of_inserted_relation_rows': matrix.rows,
                      'exact_relation_rank': rank,
                      'quotient_dimension': dimension})
    return {'coefficient_field': 'QQ',
            'method': 'all positioned quadratic-relation insertions in V tensor n',
            'dimensions': dimensions, 'rank_calculations': ranks}


def unbalanced_dual_certificate(multiplication, relations, reverse_relations):
    """Finite checks supporting the paper's all-degree free-quotient argument."""
    support_columns = [4*a+b for a in (2, 3) for b in (2, 3)]
    assert multiplication[:, support_columns] == sp.zeros(8, 4)
    support_relations = sp.zeros(4, 16)
    for row, column in enumerate(support_columns):
        support_relations[row, column] = 1
    assert sp.Matrix.vstack(relations, support_relations).to_DM().rank() == 8
    assert sp.Matrix.vstack(reverse_relations, support_relations).to_DM().rank() == 8
    # The chosen bases give the same relation space in both directions.
    assert sp.Matrix.vstack(relations, reverse_relations).to_DM().rank() == 8
    dual_relations = [sp.Matrix.hstack(*r.nullspace()).T
                      for r in (relations, reverse_relations)]
    for original, dual in zip((relations, reverse_relations), dual_relations):
        assert dual.shape == (8, 16) and dual.to_DM().rank() == 8
        assert original*dual.T == sp.zeros(8, 8)
        assert dual[:, support_columns] == sp.zeros(8, 4)
    primal = quadratic_tensor_dimensions([relations, reverse_relations])
    dual = quadratic_tensor_dimensions(dual_relations)
    assert primal['dimensions'] == [1, 4, 8, 12, 16]
    assert dual['dimensions'] == [1, 4, 8, 12, 25]
    euler_defect = sum((-1)**j*dual['dimensions'][j]*primal['dimensions'][4-j]
                       for j in range(5))
    assert euler_defect == 9
    assert 2**5 > 4*5
    return {'alternating_multidegrees': [[1, 3], [3, 1]],
            'support_subspace_basis_indices': [2, 3],
            'adjacent_support_tensor_square_in_both_relation_spaces': True,
            'chosen_bases_give_period_one_relation_space': True,
            'quadratic_dual_free_two_arrow_quotient': True,
            'primal_quadratic_tensor_quotient': primal,
            'quadratic_dual': dual,
            'internal_degree_four_koszul_euler_defect': int(euler_defect),
            'degree_five_free_quotient_lower_bound': 2**5,
            'degree_five_koszul_required_dimension': 4*5,
            'non_koszul_contradiction': True,
            'section_hilbert_source': 'The paper proves h_n=4n by normalization for every positive multidegree. The tensor quotient is checked only through degree four.'}


def compute_certificate(progress=lambda _: None):
    overlap = fourfold_critical_overlaps()
    progress(f"fourfold line: {overlap['number_of_critical_overlaps']} universal critical overlaps")
    cases = []
    for difference in (0, 1):
        relations = fourfold_relations(difference)
        projections = [graph_projection_certificate(relations, [X[2]**2, X[3]**2], side)
                       for side in (0, 1)]
        assert all(p['graph_projection_certified'] for p in projections)
        assert all(p['quartic_minor_rank'] == 19 for p in projections)
        assert all(p['affine_charts'][0]['actual_quartic_ideal_basis']
                   == ['x2**2', 'x3**2'] for p in projections)
        cases.append({'name': f'fourfold_line_difference_{difference}',
                      'difference': difference, 'balanced': True,
                      'relations': relations.tolist(), 'projections': projections})
        progress(f'fourfold line difference={difference}: both exact graph projections')

    u, v = sp.symbols('u v')
    bundle = [(1, 1), (u, v**3), (0, v), (0, v**2)]
    swapped = [(1, 1), (u**3, v), (u, 0), (u**2, 0)]
    quadrics = [X[2]**2-X[0]*X[3], X[3]**2-X[1]*X[2]]
    unbalanced = None
    for name, right, degrees, balanced in (
            ('line_twisted_cubic_balanced', bundle, (1, 3), True),
            ('line_twisted_cubic_swapped', swapped, (3, 1), False)):
        multiplication, relations = two_component_relations(bundle, (1, 3), right, degrees)
        projections = [graph_projection_certificate(relations, quadrics, side) for side in (0, 1)]
        assert all(p['graph_projection_certified'] for p in projections)
        if not balanced:
            assert all(p['quartic_minor_rank'] == 18 and p['joint_quartic_curve_rank'] == 19
                       and not p['fast_quartic_span_condition'] for p in projections)
            reverse_multiplication, reverse_relations = two_component_relations(
                swapped, (3, 1), bundle, (1, 3))
            assert reverse_multiplication[:, [10, 11, 14, 15]] == sp.zeros(8, 4)
            unbalanced = unbalanced_dual_certificate(multiplication, relations, reverse_relations)
        cases.append({'name': name, 'source_multidegree': [1, 3],
                      'target_pullback_multidegree': list(degrees), 'balanced': balanced,
                      'multiplication_rank': multiplication.rank(),
                      'relations': relations.tolist(), 'projections': projections})
        progress(f'{name}: exact graph, degree balance={balanced}')
        if not balanced:
            progress('unbalanced alternating sequence: dual dimensions 1,4,8,12,25; Koszul Euler defect 9')

    assert nodal_section_dimension((4, -4)) == 3
    assert nodal_section_dimension((0, 0)) == 1
    assert nodal_section_dimension((0, 0), infinity_gluing=2) == 0
    balance = {'swapped_difference_multidegree': [2, -2],
               'swapped_square_multidegree': [4, -4],
               'swapped_square_h0': 3,
               'supported_section_basis_on_first_component': ['u', 'u**2', 'u**3'],
               'all_sections_zero_on_second_component': True,
               'swapped_square_globally_generated': False,
               'trivial_multidegree_zero_h0': 1,
               'nontrivial_gluing_multidegree_zero_h0': 0}
    return {'field': 'QQ', 'fourfold_critical_overlaps': overlap,
            'graph_cases': cases, 'balance_test': balance,
            'unbalanced_alternating_counterexample': unbalanced,
            'scope': 'Exact finite models, universal quadratic overlaps, and the unbalanced alternating example through tensor degree four. Its free-two-arrow dual quotient supports the paper proof of non-Koszulity. General Fourier--Mukai and family-stratification proofs remain separate.'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--certificate-json', type=Path)
    args = parser.parse_args()
    started = perf_counter()
    certificate = compute_certificate(lambda msg: print(f'{perf_counter()-started:.3f}s: {msg}', flush=True))
    # SymPy integers occur in exact relation matrices.
    canonical = json.dumps(certificate, sort_keys=True, separators=(',', ':'), default=int)
    if args.certificate_json:
        args.certificate_json.parent.mkdir(parents=True, exist_ok=True)
        args.certificate_json.write_text(json.dumps(certificate, indent=2, sort_keys=True, default=int)+'\n')
    print(json.dumps({'status': 'PASS', 'elapsed_seconds': round(perf_counter()-started, 3),
                      'certificate_sha256': hashlib.sha256(canonical.encode()).hexdigest()}, indent=2))


if __name__ == '__main__':
    main()
