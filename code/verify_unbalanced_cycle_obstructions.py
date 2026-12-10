#!/usr/bin/env python3
"""Exact graph and first Koszul obstruction for an unbalanced three-cycle.

The section multiplication is regenerated on three normalized projective
lines.  All positioned quadratic relations through degree five are checked
over QQ, independently of signed-word quotient bases.  Those bases are
then used to construct the actual right Koszul differentials, check d^2=0,
and verify a three-term homology cycle with a separating functional.

The all-degree section Hilbert function and the symbolic non-boundary
argument are proved in unbalanced-graph-obstructions.tex.  This program
does not infer all-degree quadraticity from finite Hilbert agreement.

as-decidability, 2026-12-11 / v0.26.
"""

import argparse
import hashlib
import json
from pathlib import Path
from time import perf_counter

import sympy as sp

from verify_balanced_curve_certificates import quadratic_tensor_dimensions
from verify_geometric_incidence import X, graph_projection_certificate


LETTERS = 'abcx'


def word_index(word):
    answer = 0
    for letter in word:
        answer = 4*answer + LETTERS.index(letter)
    return answer


def word_string(index, length):
    letters = []
    for _ in range(length):
        letters.append(LETTERS[index % 4])
        index //= 4
    assert index == 0
    return ''.join(reversed(letters))


def relation_matrix(polynomials):
    matrix = sp.zeros(len(polynomials), 16)
    for row, polynomial in enumerate(polynomials):
        for word, coefficient in polynomial.items():
            assert len(word) == 2
            matrix[row, word_index(word)] = coefficient
    return matrix


def normalized_cycle_basis(degrees):
    """Infinity on component j is glued to zero on component j+1."""
    count = len(degrees)
    parameters = sp.symbols(f't0:{count}')
    basis = []
    for node in range(count):
        section = [0]*count
        section[node] = 1
        previous = (node-1) % count
        section[previous] = parameters[previous]**degrees[previous]
        basis.append(section)
    for component, degree in enumerate(degrees):
        for exponent in range(1, degree):
            section = [0]*count
            section[component] = parameters[component]**exponent
            basis.append(section)
    assert len(basis) == sum(degrees)
    return parameters, basis


def stationary_section_multiplication():
    """L has degrees (2,1,1), tau^* L has degrees (1,2,1)."""
    parameters, left = normalized_cycle_basis((2, 1, 1))
    _, right_nodes = normalized_cycle_basis((1, 2, 1))
    # Pullback by tau sends node j to node j+1; use tau^*(a,b,c,x).
    right = [right_nodes[j] for j in (1, 2, 0, 3)]
    product_degrees = (3, 3, 2)
    columns = []
    for first in left:
        for second in right:
            products = [sp.Poly(f*g, t)
                        for f, g, t in zip(first, second, parameters)]
            for component in range(3):
                assert (products[component].nth(product_degrees[component])
                        == products[(component+1) % 3].nth(0))
            columns.append(
                [p.nth(0) for p in products]
                + [p.nth(j) for p, degree in zip(products, product_degrees)
                   for j in range(1, degree)])
    return sp.Matrix.hstack(*[sp.Matrix(column) for column in columns])


def signed_word_quotient(relations, degree):
    """Quotient by every insertion of signed binomial/monomial relations.

    A component of the signed word graph has dimension one unless a
    monomial relation or an inconsistent sign cycle kills it.  This is
    exact over QQ, and gives both basis representatives and reduction maps.
    """
    total = 4**degree
    parent, signs = list(range(total)), [1]*total
    killed, sizes = [False]*total, [1]*total

    def find(word):
        if parent[word] != word:
            old_parent = parent[word]
            root, sign = find(old_parent)
            signs[word] *= sign
            parent[word] = root
        return parent[word], signs[word]

    def union(first, second, coefficient):
        # word(first) = coefficient * word(second), coefficient in {+1,-1}.
        root_first, sign_first = find(first)
        root_second, sign_second = find(second)
        if root_first == root_second:
            if sign_first != coefficient*sign_second:
                killed[root_first] = True
            return
        if sizes[root_first] < sizes[root_second]:
            root_first, root_second = root_second, root_first
            sign_first, sign_second = sign_second, sign_first
        parent[root_second] = root_first
        signs[root_second] = sign_first*coefficient*sign_second
        sizes[root_first] += sizes[root_second]
        killed[root_first] = killed[root_first] or killed[root_second]

    terms = []
    for row in relations.tolist():
        nonzero = [(index, int(value)) for index, value in enumerate(row) if value]
        assert len(nonzero) in (1, 2)
        assert all(abs(value) == 1 for _, value in nonzero)
        terms.append(nonzero)
    for position in range(degree-1):
        suffix_count = 4**(degree-position-2)
        for prefix in range(4**position):
            for suffix in range(suffix_count):
                for relation in terms:
                    index, coefficient = relation[0]
                    first = (16*prefix+index)*suffix_count+suffix
                    if len(relation) == 1:
                        killed[find(first)[0]] = True
                    else:
                        other, scalar = relation[1]
                        second = (16*prefix+other)*suffix_count+suffix
                        union(first, second, -scalar//coefficient)
    minima = {}
    for word in range(total):
        root, _ = find(word)
        if not killed[root] and root not in minima:
            minima[root] = word
    representatives = sorted(minima.values())
    indices = {find(word)[0]: index
               for index, word in enumerate(representatives)}
    reductions = {}
    for word in range(total):
        root, sign = find(word)
        if not killed[root]:
            index = indices[root]
            reductions[word] = (index, sign*find(representatives[index])[1])
    return representatives, reductions


def koszul_differentials(algebra, dual, maximum=5):
    """K_p=(quadratic dual_p)^*; differential splits the last tensor letter."""
    primal = {degree: signed_word_quotient(algebra, degree)
              for degree in range(maximum+1)}
    diagonal = {degree: signed_word_quotient(dual, degree)
                for degree in range(maximum+1)}
    results, final_matrices = [], None
    for internal in range(1, maximum+1):
        dimensions = [len(diagonal[p][0])*len(primal[internal-p][0])
                      for p in range(internal+1)]
        matrices, ranks = {}, {0: 0, internal+1: 0}
        for homological in range(1, internal+1):
            tail = internal-homological
            source_tail_size = len(primal[tail][0])
            target_tail_size = len(primal[tail+1][0])
            matrix = sp.zeros(dimensions[homological-1], dimensions[homological])
            for prefix_index, prefix in enumerate(diagonal[homological-1][0]):
                for letter in range(4):
                    source = diagonal[homological][1].get(4*prefix+letter)
                    if source is None:
                        continue
                    source_index, coefficient = source
                    for tail_index, suffix in enumerate(primal[tail][0]):
                        target = primal[tail+1][1].get(letter*4**tail+suffix)
                        if target is not None:
                            target_index, sign = target
                            matrix[prefix_index*target_tail_size+target_index,
                                   source_index*source_tail_size+tail_index] += coefficient*sign
            matrices[homological] = matrix
            ranks[homological] = int(matrix.to_DM().convert_to(sp.QQ).rank())
        for homological in range(2, internal+1):
            assert (matrices[homological-1]*matrices[homological]
                    == sp.zeros(dimensions[homological-2], dimensions[homological]))
        homology = [dimensions[p]-ranks[p]-ranks[p+1]
                    for p in range(internal+1)]
        assert homology == ([0]*6 if internal < 5 else [0, 0, 0, 1, 0, 0])[:internal+1]
        results.append({'internal_degree': internal,
                        'term_dimensions_in_homological_order': dimensions,
                        'differential_ranks_d1_upwards': [ranks[p] for p in range(1, internal+1)],
                        'homology_dimensions': homology,
                        'all_differential_compositions_zero': True})
        if internal == 5:
            final_matrices = matrices

    # A compact cycle, independent of the full rank computation.
    cycle = sp.zeros(len(diagonal[3][0])*len(primal[2][0]), 1)
    support = [('abc', 'ab'), ('axx', 'cb'), ('bxx', 'ac')]
    for first, second in support:
        ki = diagonal[3][0].index(word_index(first))
        ai = primal[2][0].index(word_index(second))
        cycle[ki*len(primal[2][0])+ai] = 1
    functional = sp.zeros(1, cycle.rows)
    functional[0, diagonal[3][0].index(word_index('abc'))*len(primal[2][0])
               + primal[2][0].index(word_index('ab'))] = 1
    assert final_matrices[3]*cycle == sp.zeros(final_matrices[3].rows, 1)
    assert functional*final_matrices[4] == sp.zeros(1, final_matrices[4].cols)
    assert (functional*cycle)[0] == 1
    # Identities used in the paper's symbolic cycle/non-boundary proof.
    assert word_index('cab') not in primal[3][1]
    assert primal[3][1][word_index('xcb')] == primal[3][1][word_index('aab')]
    assert primal[3][1][word_index('xac')] == primal[3][1][word_index('bab')]
    assert word_index('abca') not in diagonal[4][1]
    assert word_index('abcc') not in diagonal[4][1]
    for representative, expected in (
            ('abc', {'abc': 1, 'axa': -1, 'bxb': -1, 'cab': 1, 'ccc': -1}),
            ('axx', {'axx': 1}),
            ('bxx', {'bxx': 1, 'cax': -1})):
        index = diagonal[3][0].index(word_index(representative))
        actual = {word_string(word, 3): sign
                  for word, (column, sign) in diagonal[3][1].items() if column == index}
        assert actual == expected
    return {'coefficient_field': 'QQ', 'complexes': results,
            'cycle_support_K3_tensor_A2': support,
            'separating_functional': 'coefficient of K_abc tensor ab',
            'cycle_is_closed': True, 'functional_kills_all_boundaries': True,
            'functional_cycle_pairing': 1,
            'primal_word_bases': {str(n): [word_string(w, n) for w in primal[n][0]]
                                  for n in range(maximum+1)},
            'dual_word_bases': {str(n): [word_string(w, n) for w in diagonal[n][0]]
                                for n in range(maximum+1)}}


def universal_cycle_certificate():
    """Symbolic identities over QQ[u^+-1,v^+-1,w^+-1], without rank extrapolation."""
    u, v, w = sp.symbols('u v w', nonzero=True)

    def add(*polynomials):
        result = {}
        for polynomial in polynomials:
            for word, coefficient in polynomial.items():
                result[word] = result.get(word, 0)+coefficient
        return {word: sp.cancel(coefficient) for word, coefficient in result.items()
                if sp.cancel(coefficient) != 0}

    def scaled(polynomial, scalar):
        return {word: scalar*coefficient for word, coefficient in polynomial.items()}

    def surround(polynomial, prefix='', suffix=''):
        return {prefix+word+suffix: coefficient for word, coefficient in polynomial.items()}

    rel = [{'ax': 1}, {'cc': 1, 'ab': -u}, {'ca': 1, 'bx': -v},
           {'cx': 1, 'bb': -v}, {'xc': 1, 'aa': -w},
           {'xa': 1, 'bc': -1/w}, {'xb': 1}, {'xx': 1}]
    dual_rel = [{'ac': 1}, {'ba': 1}, {'cb': 1}, {'aa': 1, 'xc': w},
                {'ab': 1, 'cc': u}, {'bx': 1, 'ca': v},
                {'bb': 1, 'cx': v}, {'bc': 1, 'xa': 1/w}]
    R, D = relation_matrix(rel), relation_matrix(dual_rel)
    assert R*D.T == sp.zeros(8, 8)
    kappa = {'abc': 1, 'axa': -w, 'bxb': -v, 'cab': 1, 'ccc': -1/u}
    assert add(scaled(surround(rel[1], suffix='c'), -1/u),
               scaled(surround(rel[0], suffix='a'), -w),
               surround(rel[2], suffix='b')) == kappa
    assert add(scaled(surround(rel[5], prefix='a'), -w),
               scaled(surround(rel[6], prefix='b'), -v),
               scaled(surround(rel[1], prefix='c'), -1/u)) == kappa
    assert add(surround(rel[0], suffix='x')) == add(surround(rel[7], prefix='a'))
    assert add(scaled(surround(rel[2], suffix='x'), -1/v)) == add(
        surround(rel[7], prefix='b'), scaled(surround(rel[0], prefix='c'), -1/v))
    # These three primal identities make the universal displayed cycle closed.
    assert add(surround(rel[2], suffix='b'),
               scaled(surround(rel[6], prefix='b'), v)) == {'cab': 1}
    assert add(surround(rel[4], suffix='b')) == {'xcb': 1, 'aab': -w}
    assert add(surround(rel[5], suffix='c'),
               scaled(surround(rel[1], prefix='b'), 1/w)) == {'xac': 1, 'bab': -u/w}
    assert sp.cancel(1 - (v*w/u)*(1/v)*(u/w)) == 0
    # Dual ideal membership proves that the separating functional kills d4.
    assert add(scaled(surround(dual_rel[5], prefix='ab'), 1/v),
               scaled(surround(dual_rel[6], prefix='a', suffix='x'), -1/v),
               surround(dual_rel[0], suffix='xx')) == {'abca': 1}
    assert add(scaled(surround(dual_rel[4], prefix='ab'), 1/u),
               scaled(surround(dual_rel[1], prefix='a', suffix='b'), -1/u)) == {'abcc': 1}

    # Separate diagonal changes on the two P3 factors reduce the graph to u=v=w=1.
    source = [1, 1, v**2*w/u, 1]
    target = [1, (v*w/u)**2, w, v*w/u]
    assert sp.cancel(source[0]*source[1]-source[3]**2) == 0
    assert sp.cancel(target[0]*target[1]-target[3]**2) == 0
    baseline = R.subs({u: 1, v: 1, w: 1})
    row_factors = []
    for row in range(8):
        transformed = [sp.cancel(R[row, column]*source[column//4]*target[column % 4])
                       for column in range(16)]
        pivot = next(column for column in range(16) if baseline[row, column] != 0)
        factor = sp.cancel(transformed[pivot]/baseline[row, pivot])
        assert factor != 0
        assert all(sp.cancel(transformed[column]-factor*baseline[row, column]) == 0
                   for column in range(16))
        row_factors.append(str(factor))
    return {'coefficient_ring': 'QQ[u^+-1,v^+-1,w^+-1]',
            'primal_dual_orthogonality': True,
            'kappa_in_both_tensor_intersections': True,
            'cycle_coefficient_of_v0_tensor_ac': 'v*w/u',
            'primal_cycle_identities': True,
            'dual_abca_and_abcc_in_relation_ideal': True,
            'separating_functional_cycle_pairing': 1,
            'source_diagonal': [str(x) for x in source],
            'target_diagonal': [str(x) for x in target],
            'graph_row_factors': row_factors,
            'scope': 'A nonzero H_(3,5) and exact fast graphs for every nonzero parameter. Its precise dimension and earlier exactness are computed only at u=v=w=1.'}


def compute_certificate(progress=lambda _: None):
    relations = relation_matrix([
        {'ax': 1}, {'cc': 1, 'ab': -1}, {'ca': 1, 'bx': -1},
        {'cx': 1, 'bb': -1}, {'xc': 1, 'aa': -1}, {'xa': 1, 'bc': -1},
        {'xb': 1}, {'xx': 1}])
    multiplication = stationary_section_multiplication()
    assert multiplication.shape == (8, 16)
    assert multiplication.to_DM().rank() == relations.to_DM().rank() == 8
    assert multiplication*relations.T == sp.zeros(8, 8)
    dual = relation_matrix([
        {'ac': 1}, {'ba': 1}, {'cb': 1}, {'aa': 1, 'xc': 1},
        {'ab': 1, 'cc': 1}, {'bx': 1, 'ca': 1},
        {'bb': 1, 'cx': 1}, {'bc': 1, 'xa': 1}])
    assert dual.to_DM().rank() == 8 and relations*dual.T == sp.zeros(8, 8)
    progress('normalized section multiplication and both quadratic relation spaces')
    quadrics = [X[0]*X[1]-X[3]**2, X[2]*X[3]]
    projections = [graph_projection_certificate(relations, quadrics, side)
                   for side in (0, 1)]
    assert all(p['graph_projection_certified'] and p['fast_quartic_span_condition']
               and p['quartic_minor_rank'] == 19
               and p['cubic_minor_rank_in_degree_three'] == 20 for p in projections)
    progress('both exact graph projections and fast minor ranks 19/20')
    primal = quadratic_tensor_dimensions([relations], 5)
    dual_dimensions = quadratic_tensor_dimensions([dual], 5)
    assert primal['dimensions'] == [1, 4, 8, 12, 16, 20]
    assert dual_dimensions['dimensions'] == [1, 4, 8, 12, 16, 21]
    progress('independent full tensor QQ ranks through degree five')
    complexes = koszul_differentials(relations, dual)
    for degree in range(6):
        assert len(complexes['primal_word_bases'][str(degree)]) == primal['dimensions'][degree]
        assert len(complexes['dual_word_bases'][str(degree)]) == dual_dimensions['dimensions'][degree]
    progress('right Koszul complexes: first obstruction H_(3,5)=1, explicit cycle and functional')
    universal = universal_cycle_certificate()
    progress('universal nonzero cycle and fast graph equivalence over the Laurent parameter ring')
    return {'field': 'QQ', 'letters': LETTERS,
            'source_multidegree': [2, 1, 1], 'pullback_multidegree': [1, 2, 1],
            'component_automorphism_order': 3,
            'section_multiplication': multiplication.tolist(),
            'relations': relations.tolist(), 'quadratic_dual_relations': dual.tolist(),
            'graph_projections': projections,
            'primal_tensor_quotient': primal, 'dual_tensor_quotient': dual_dimensions,
            'koszul_complexes_and_witness': complexes,
            'universal_cycle': universal,
            'scope': 'The section Hilbert function is proved in all degrees in the paper. Tensor quotients and actual right Koszul complexes are checked only through internal degree five. No assertion of all-degree quadraticity or ambient AS/non-AS status is inferred.'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--certificate-json', type=Path)
    args = parser.parse_args()
    started = perf_counter()
    certificate = compute_certificate(
        lambda text: print(f'{perf_counter()-started:.3f}s: {text}', flush=True))
    canonical = json.dumps(certificate, sort_keys=True, separators=(',', ':'), default=int)
    if args.certificate_json:
        args.certificate_json.parent.mkdir(parents=True, exist_ok=True)
        args.certificate_json.write_text(json.dumps(certificate, indent=2, sort_keys=True, default=int)+'\n')
    print(json.dumps({'status': 'PASS', 'elapsed_seconds': round(perf_counter()-started, 3),
                      'certificate_sha256': hashlib.sha256(canonical.encode()).hexdigest()}, indent=2))


if __name__ == '__main__':
    main()
