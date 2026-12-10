#!/usr/bin/env python3
"""Exact boundary certificates for the indexed Klein family (v0.10).

2026-12-10.  Four rational fibers have binomial Frobenius quadratic duals
but a degree-seven Hilbert defect.  At u=1/2 both Koszul complexes are
checked degree by degree, including every differential composition.
Two further rational fibers have new central quartic systems certified
by their finite central quotients over F_1009.  The positive conclusion
uses the previously proved generic AS regularity of this same family.
Two irreducible algebraic exceptional factors are certified using a
residue root over F_1009 and F_1013, with the arithmetic lifting argument
in the paper.  Their number-field roots are not approximated numerically.

No generic row-reduced relation basis is specialized at a pole: input_at
first constructs the specialized tensor and then chooses its relations.
Dependencies: SymPy and NumPy, as for verify_indexed_klein_certificate.
"""

import argparse
from contextlib import redirect_stdout
from functools import reduce
import hashlib
import io
from itertools import product
import json
from math import comb, gcd
from operator import xor
from pathlib import Path
from time import perf_counter

import sympy as sp
import numpy as np
import verify_indexed_klein_certificate as point


def input_at(value):
    """Return (specialized tensor W, newly chosen relation bases)."""
    value = sp.Rational(value)
    assert value not in (sp.Rational(5, 3), sp.Rational(142, 159))
    u = sp.Matrix([[1, 2], [3, 5]])
    v = sp.Matrix([[2, 3], [5, 7]])
    s = sp.Matrix([[value, 1], [5, 3]])
    second = sp.Matrix([[sp.Rational(123, 196), 1],
                        [5, (1065*value-795)/(159*value-142)]])
    w = point.gram(u, v, s, second)
    return w, point.relations_from_gram(w)


def dimensions(basis, maximum):
    return [[sum(len(basis[p, n, h]) for h in range(4))
             for n in range(maximum+1)] for p in range(4)]


def color(word):
    return reduce(xor, word, 0)


def component_words(basis, position, degree):
    if degree < 0:
        return []
    return [word for h in range(4) for word in basis.get((position % 4, degree, h), [])]


def rational_probe(value, maximum):
    w, relations = input_at(value)
    assert w.rank() == 6
    basis, image = point.paths(relations, maximum)
    dual = point.quadratic_dual(relations)
    dual_basis, dual_image = point.paths(dual, 5)
    dual_dimensions = dimensions(dual_basis, 5)
    assert dual_dimensions == [[1, 4, 6, 4, 1, 0]]*4
    frobenius = point.frobenius_ranks(dual_basis, dual_image)
    centers = [point.commuting_space(basis, image, h, 0) for h in range(4)]
    center_dimensions = [matrix.cols for matrix in centers]
    assert center_dimensions == [3, 2, 0, 0]
    record = {'parameter': str(value), 'tensor_rank': w.rank(),
              'A_dimensions': dimensions(basis, maximum),
              'dual_dimensions_QQ': dual_dimensions,
              'Frobenius_ranks_QQ': frobenius, 'center_dimensions': center_dimensions}
    return record, relations, basis, image, dual_basis, dual_image, centers


def primitive_centers(basis, spaces):
    centers = []
    for h, choices in [(0, [[1, 3, 5], [2, 7, 11]]), (1, [[1, 0], [0, 1]])]:
        for coefficients in choices:
            vector = spaces[h]*sp.Matrix(coefficients)
            vector *= sp.ilcm(*(entry.q for entry in vector))
            vector /= reduce(gcd, map(int, vector))
            positions, offset = [], 0
            for p in range(4):
                words = basis[p, 4, h]
                positions.append({word: int(vector[offset+j])
                                  for j, word in enumerate(words) if vector[offset+j]})
                offset += len(words)
            centers.append((h, positions))
    return centers


def positive_rational_certificate(value, prime=1009):
    record, relations, basis, image, _, _, spaces = rational_probe(value, 5)
    assert record['A_dimensions'] == [[1, 4, 10, 20, 35, 56]]*4
    centers = primitive_centers(basis, spaces)
    for h, positions in centers:
        for p, letter in product(range(4), repeat=2):
            difference = sp.zeros(len(basis[p, 5, h ^ letter]), 1)
            for word, coefficient in positions[p].items():
                difference += coefficient*image(p, word+(letter,))
            for word, coefficient in positions[(p+1) % 4].items():
                difference -= coefficient*image(p, (letter,)+word)
            assert difference.is_zero_matrix
    rules = point.relation_rules(relations, prime)
    for h, positions in centers:
        for p in range(4):
            rules[p].append((h, {word: coefficient % prime
                                 for word, coefficient in positions[p].items()}))
    with redirect_stdout(io.StringIO()):
        _, _, quotient_dimensions = point.modular_paths(rules, 13, prime, 'central quotient')
    expected = [1, 4, 10, 20, 31, 40, 44, 40, 31, 20, 10, 4, 1, 0]
    assert quotient_dimensions == [expected]*4
    record.update({
        'prime': prime, 'central_quotient_dimensions_modp': quotient_dimensions,
        'centers': [{'color': h, 'positions': [
            [{'word': list(word), 'coefficient': coefficient}
             for word, coefficient in sorted(part.items())] for part in positions]}
                    for h, positions in centers],
        'scope': 'Positive recognition uses the proved generic AS lower bound, the central quotient upper bound after reduction, and the QQ Frobenius check. No A_modp through degree 14 is asserted.'})
    return record


def modular_relations_at(value, prime):
    """Specialize all tensor contractions, then choose columns over F_p."""
    tensor, _ = input_at(value)
    matrix = np.array([[point.residue(c, prime) for c in row]
                       for row in tensor.tolist()], dtype=np.int64)
    flip = [4*j+i for i, j in product(range(4), repeat=2)]
    relations = []
    for current in [matrix, matrix.T]:
        free, _ = point.quotient_projection(current.tolist(), 16, prime)
        pivots = [i for i in range(16) if i not in free]
        assert len(pivots) == 6
        part = []
        for row in current[:, pivots].T:
            colors = {int(i)//4 ^ int(i) % 4 for i in np.flatnonzero(row)}
            assert len(colors) == 1
            part.append((colors.pop(), row.tolist()))
        relations.extend([part, [(h, [row[i] for i in flip]) for h, row in part]])
    return relations


def modular_rules(relations):
    return [[(h, {divmod(i, 4): int(c) for i, c in enumerate(row) if c})
             for h, row in part] for part in relations]


def modular_dual_relations(relations, prime):
    dual = []
    for part in relations:
        free, projection = point.quotient_projection([row for _, row in part], 16, prime)
        assert len(free) == 10
        current = []
        for row in projection:
            colors = {int(i)//4 ^ int(i) % 4 for i in np.flatnonzero(row)}
            assert len(colors) == 1
            current.append((colors.pop(), row.tolist()))
        dual.append(current)
    return dual


def modular_centers(basis, image, prime):
    centers, center_dimensions = [], []
    for h in range(4):
        sizes = [len(basis[p, 4, h]) for p in range(4)]
        offsets = [sum(sizes[:p]) for p in range(5)]
        rows = []
        for p, letter in product(range(4), repeat=2):
            following = (p+1) % 4
            left = np.column_stack([image(p, word+(letter,)) for word in basis[p, 4, h]])
            right = np.column_stack([image(p, (letter,)+word) for word in basis[following, 4, h]])
            block = np.zeros((left.shape[0], offsets[-1]), dtype=np.int64)
            block[:, offsets[p]:offsets[p+1]] = left
            block[:, offsets[following]:offsets[following+1]] = -right
            rows.extend((block % prime).tolist())
        free, projection = point.quotient_projection(rows, offsets[-1], prime)
        kernel = projection.T
        assert not np.any(np.asarray(rows, dtype=np.int64) @ kernel % prime)
        center_dimensions.append(len(free))
        choices = [[1, 3, 5], [2, 7, 11]] if h == 0 else ([[1, 0], [0, 1]] if h == 1 else [])
        for choice in choices:
            assert len(choice) == len(free)
            vector = kernel @ np.array(choice, dtype=np.int64) % prime
            positions = [{word: int(vector[offsets[p]+j])
                          for j, word in enumerate(basis[p, 4, h])
                          if vector[offsets[p]+j]} for p in range(4)]
            centers.append((h, positions))
    assert center_dimensions == [3, 2, 0, 0]
    assert len(centers) == 4
    return center_dimensions, centers


def algebraic_boundary_certificate(coefficients, prime, value):
    """One modular point certifies every characteristic-zero root of f."""
    variable = sp.Symbol('t')
    polynomial = sp.Poly.from_list(coefficients, gens=variable, domain=sp.ZZ)
    assert polynomial.degree() > 0 and polynomial.content() == 1
    assert polynomial.is_irreducible
    assert sp.isprime(prime)
    assert int(polynomial.eval(value)) % prime == 0
    denominator = 196*8275*(3*value-5)*(159*value-142)
    assert denominator % prime != 0
    relations = modular_relations_at(value, prime)
    with redirect_stdout(io.StringIO()):
        basis, image, a_dimensions = point.modular_paths(modular_rules(relations), 5, prime, 'A')
        dual_basis, dual_image, e_dimensions = point.modular_paths(
            modular_rules(modular_dual_relations(relations, prime)), 5, prime, 'E')
    assert a_dimensions == [[1, 4, 10, 20, 35, 56]]*4
    assert e_dimensions == [[1, 4, 6, 4, 1, 0]]*4
    frobenius = point.frobenius_ranks(dual_basis, dual_image, prime)
    center_dimensions, centers = modular_centers(basis, image, prime)
    rules = modular_rules(relations)
    for h, positions in centers:
        for p in range(4):
            rules[p].append((h, positions[p]))
    with redirect_stdout(io.StringIO()):
        _, _, c_dimensions = point.modular_paths(rules, 13, prime, 'C')
    expected = [1, 4, 10, 20, 31, 40, 44, 40, 31, 20, 10, 4, 1, 0]
    assert c_dimensions == [expected]*4
    return {'irreducible_polynomial_coefficients': coefficients,
            'prime': prime, 'residue_root': value, 'A_dimensions_modp': a_dimensions,
            'E_dimensions_modp': e_dimensions, 'Frobenius_ranks_modp': frobenius,
            'center_dimensions_modp': center_dimensions,
            'central_quotient_dimensions_modp': c_dimensions,
            'centers_modp': [{'color': h, 'positions': [
                [{'word': list(word), 'coefficient': coefficient}
                 for word, coefficient in sorted(part.items())] for part in positions]}
                            for h, positions in centers],
            'scope': 'The irreducible factor specializes to this modular point. Equal low-degree dimensions and center rank give local freeness and lift the chosen centers. Generic AS lower bounds plus the finite central quotient bounds prove AS regularity at the number-field point and all its complex embeddings.'}


def koszul_components(algebra_basis, algebra_image, dual_basis, dual_image,
                      maximum, resolution_length):
    """Exact homogeneous Koszul-complex matrices, split by Klein color.

    Coefficient spaces are dual to the indicated dual-algebra word bases.
    Multiplication in that dual supplies the linear differential.  Missing
    degrees are used only above a computed vanishing degree, checked here.
    """
    for basis, needed in [(algebra_basis, maximum), (dual_basis, resolution_length)]:
        last = max(n for p, n, h in basis)
        assert last >= needed or all(not basis[p, last, h] for p, h in product(range(4), repeat=2))
    structure = {}
    for p in range(4):
        for r in range(1, resolution_length+1):
            for source in component_words(dual_basis, p, r):
                structure[p, r, source] = []
            for target in component_words(dual_basis, p, r-1):
                for letter in range(4):
                    h = color(target) ^ letter
                    coefficients = dual_image(p, target+(letter,))
                    for source, coefficient in zip(dual_basis[p, r, h], coefficients):
                        if coefficient:
                            structure[p, r, source].append((target, letter, coefficient))
    records = []
    for n in range(1, maximum+1):
        components = []
        for p in range(4):
            total_homology = [0]*(resolution_length+1)
            total_ranks = [0]*(resolution_length+2)
            total_dimensions = [0]*(resolution_length+1)
            for h in range(4):
                terms, indices = [], []
                for r in range(resolution_length+1):
                    term = [(e, a) for e in component_words(dual_basis, p, r)
                            for a in component_words(algebra_basis, p+r, n-r)
                            if color(e) ^ color(a) == h]
                    terms.append(term)
                    indices.append({pair: j for j, pair in enumerate(term)})
                maps, ranks = [], [0]*(resolution_length+2)
                for r in range(1, resolution_length+1):
                    entries = {}
                    for j, (e_source, a_source) in enumerate(terms[r]):
                        for e_target, letter, coefficient in structure[p, r, e_source]:
                            target_color = color(a_source) ^ letter
                            values = algebra_image((p+r-1) % 4, (letter,)+a_source)
                            target_words = algebra_basis[(p+r-1) % 4, n-r+1, target_color]
                            for a_target, value in zip(target_words, values):
                                if value:
                                    i = indices[r-1][e_target, a_target]
                                    entries[i, j] = entries.get((i, j), 0)+coefficient*value
                    matrix = sp.SparseMatrix(len(terms[r-1]), len(terms[r]), entries).to_DM().convert_to(sp.QQ)
                    if maps:
                        assert (maps[-1]*matrix).is_zero_matrix
                    maps.append(matrix)
                    ranks[r] = matrix.rank()
                homology = [len(terms[r])-ranks[r]-ranks[r+1]
                            for r in range(resolution_length+1)]
                assert min(homology) >= 0
                total_homology = [a+b for a, b in zip(total_homology, homology)]
                total_ranks = [a+b for a, b in zip(total_ranks, ranks)]
                total_dimensions = [a+len(b) for a, b in zip(total_dimensions, terms)]
            components.append({'start': p, 'dimensions': total_dimensions,
                               'ranks': total_ranks[1:resolution_length+1],
                               'homology': total_homology})
        records.append({'internal_degree': n, 'components': components})
    return records


def assert_first_obstruction(records, homological_degree):
    for record in records:
        for component in record['components']:
            expected = [0]*len(component['homology'])
            if record['internal_degree'] == 7 and component['start'] == 2:
                expected[homological_degree] = 6
            assert component['homology'] == expected


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--certificate-json', type=Path)
    args = parser.parse_args()
    started = perf_counter()

    def report(message):
        print(f'{perf_counter()-started:.2f}s: {message}', flush=True)

    negative = []
    saved_complexes = None
    for value, defect_start in [(sp.Rational(1, 2), 2), (sp.Rational(4, 3), 0),
                                (sp.Rational(25, 21), 0), (sp.Rational(14, 25), 2)]:
        record, _, basis, image, dual_basis, dual_image, _ = rational_probe(value, 7)
        expected = [[comb(n+3, 3) for n in range(8)] for _ in range(4)]
        expected[defect_start][7] += 6
        assert record['A_dimensions'] == expected
        record['degree_seven_defect_start'] = defect_start
        record['degree_seven_defect_dimension'] = 6
        negative.append(record)
        if value == sp.Rational(1, 2):
            saved_complexes = basis, image, dual_basis, dual_image
        report(f'{value}: QQ degree-seven defect verified')

    basis, image, dual_basis, dual_image = saved_complexes
    homology_a = koszul_components(basis, image, dual_basis, dual_image, 7, 4)
    homology_e = koszul_components(dual_basis, dual_image, basis, image, 7, 7)
    assert_first_obstruction(homology_a, 2)
    assert_first_obstruction(homology_e, 5)
    assert homology_a[-1]['components'][2]['ranks'] == [126, 210, 120, 20]
    assert homology_e[-1]['components'][2]['ranks'] == [0, 0, 0, 20, 120, 210, 126]
    report('both Koszul complexes: all degrees below 7 exact, unique six-dimensional obstruction in degree 7')

    positive = []
    for value in [sp.Rational(709, 588), sp.Rational(123, 196)]:
        positive.append(positive_rational_certificate(value))
        report(f'{value}: new central quotient certificate verified')

    algebraic = []
    for coefficients, prime, value in [
        ([5565, -8947, 2386], 1009, 460),
        ([16341087102480, -88324036609914, 176340392792109,
          -154521025511676, 50236382702270], 1013, 336)]:
        algebraic.append(algebraic_boundary_certificate(coefficients, prime, value))
        report(f'degree {len(coefficients)-1} irreducible factor: modular root {value} over F_{prime} verified')

    certificate = {
        'negative_rational_fibers': negative, 'positive_rational_fibers': positive,
        'positive_algebraic_factors': algebraic,
        'koszul_obstruction_parameter': '1/2', 'Koszul_A': homology_a, 'Koszul_E': homology_e,
        'scope': 'All ranks are exact over QQ or the displayed finite field. The paper deduces the first off-diagonal Tor groups from these Koszul-complex homology computations and proves positive recognition using the already certified generic family.'}
    canonical = json.dumps(certificate, sort_keys=True, separators=(',', ':'))
    digest = hashlib.sha256(canonical.encode()).hexdigest()
    if args.certificate_json:
        args.certificate_json.parent.mkdir(parents=True, exist_ok=True)
        args.certificate_json.write_text(json.dumps(certificate, indent=2, sort_keys=True)+'\n')
    print(json.dumps({'status': 'PASS', 'sympy': sp.__version__,
                      'negative_parameters': [r['parameter'] for r in negative],
                      'positive_parameters': [r['parameter'] for r in positive],
                      'positive_algebraic_degrees': [len(r['irreducible_polynomial_coefficients'])-1 for r in algebraic],
                      'first_Koszul_failure': {'parameter': '1/2', 'internal_degree': 7,
                                               'start': 2, 'A_homological_degree': 2,
                                               'E_homological_degree': 5, 'dimension': 6},
                      'certificate_sha256': digest}, indent=2))


if __name__ == '__main__':
    main()
