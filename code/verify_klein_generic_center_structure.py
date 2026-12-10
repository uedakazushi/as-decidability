#!/usr/bin/env python3
"""Exact generic quartic-center structure on the Klein curve (v0.14).

2026-12-10.  Compute the unique quadratic relation of the five maintained
central quartics over QQ(t), its rank-five matrix and determinant factors,
and all four symmetric nonsingular corner pairings in the full-center
quotient.  No scratch files or unverified numerical interpolation are used.

Only the color-zero part of one ambient degree-eight corner is needed.
The paper uses the independently certified generic AS left-socle vanishing
to propagate the central identity to the other generic corners.  On the
explicit ambient specialization chart, centrality alone instead proves
the square of this central expression is zero; these claims are distinct.

Every chart is specified by source denominators, exact selected minors,
and quotient-projection denominators.  Optional JSON records all q
coefficients, factorizations, pairing determinants, and sufficient chart
factors.  Dependencies: SymPy, python-flint, and the adjacent verifiers.
"""

import argparse
from functools import cache, reduce
import hashlib
from itertools import combinations_with_replacement
import json
from math import gcd, lcm
from operator import xor
from pathlib import Path
from time import perf_counter

import verify_klein_full_center as center


ONE, ZERO = center.ONE_RF, center.ZERO_RF


def sum_rf(values):
    result = ZERO
    for value in values:
        result = result+value
    return result


def factor_record(polynomial):
    content, factors = polynomial.factor()
    return {'content': str(content),
            'factors': [[str(factor), int(exponent)]
                        for factor, exponent in factors]}


def encode_polynomial(polynomial):
    return [str(value) for value in polynomial.coeffs()]


def determinant(matrix):
    """Exact elimination in QQ(t); no floating-point rank decisions."""
    matrix = [list(row) for row in matrix]
    result = ONE
    for j in range(len(matrix)):
        choices = [k for k in range(j, len(matrix)) if matrix[k][j]]
        if not choices:
            return ZERO
        k = min(choices, key=lambda k: matrix[k][j].n.degree()
                +matrix[k][j].d.degree())
        if k != j:
            matrix[j], matrix[k] = matrix[k], matrix[j]
            result = -result
        pivot = matrix[j][j]
        result = result*pivot
        for k in range(j+1, len(matrix)):
            if not matrix[k][j]:
                continue
            scale = matrix[k][j]/pivot
            for column in range(j+1, len(matrix)):
                matrix[k][column] = (matrix[k][column]
                                     -scale*matrix[j][column])
    return result


def primitive_polynomials(values):
    """A primitive integer polynomial vector, with no common root."""
    denominator = center.ONE
    for value in values:
        denominator = denominator*(value.d//denominator.gcd(value.d))
    polynomials = [value.n*(denominator//value.d) for value in values]
    divisor = next(polynomial for polynomial in polynomials if polynomial)
    for polynomial in polynomials:
        if polynomial:
            divisor = divisor.gcd(polynomial)
    polynomials = [polynomial//divisor for polynomial in polynomials]
    integer_denominator = 1
    for polynomial in polynomials:
        for coefficient in polynomial.coeffs():
            integer_denominator = lcm(integer_denominator,
                                      int(coefficient.denominator))
    integral = [polynomial*integer_denominator for polynomial in polynomials]
    content = 0
    for polynomial in integral:
        for coefficient in polynomial.coeffs():
            content = gcd(content, int(coefficient))
    result = [polynomial/content for polynomial in integral]
    common = result[0]
    for polynomial in result[1:]:
        common = common.gcd(polynomial)
    assert common.degree() == 0
    assert all(coefficient.denominator == 1
               for polynomial in result for coefficient in polynomial.coeffs())
    return result


def ambient_eighth_corner(report):
    """Full defining-ideal quotients ending at vertex zero, color 0 in A8.

    Earlier degrees require all four colors.  A8 colors 1,2,3 are not
    used by the central relation and are deliberately not computed.
    """
    center.reset_factors()
    rules = center.canonical_rules()
    sections = center.center_sections()
    basis = {(0, 0, h): [()] if h == 0 else [] for h in range(4)}
    prepend, component_dimensions = {}, []

    @cache
    def image(position, word):
        if not word:
            return [ONE]
        h = reduce(xor, word, 0)
        tail = image((position+1) % 4, word[1:])
        return [sum_rf(a*b for a, b in zip(row, tail) if a and b)
                for row in prepend[position, len(word), h, word[0]]]

    for degree in range(1, 9):
        position = (-degree) % 4
        colors = range(4) if degree < 8 else [0]
        dimensions = []
        for h in colors:
            words = [(letter,)+word for letter in range(4)
                     for word in basis[(position+1) % 4, degree-1, h ^ letter]]
            begins, ends, offset = {}, {}, 0
            for letter in range(4):
                begins[letter] = offset
                offset += len(basis[(position+1) % 4, degree-1, h ^ letter])
                ends[letter] = offset
            rows = []
            for relation_color, relation in rules[position]:
                if degree < 2:
                    continue
                for tail in basis[(position+2) % 4, degree-2, h ^ relation_color]:
                    row = [ZERO]*len(words)
                    for term, coefficient in relation.items():
                        for address, value in enumerate(image(
                                (position+1) % 4, term[1:]+tail)):
                            if value:
                                column = begins[term[0]]+address
                                row[column] = row[column]+coefficient*value
                    rows.append(row)
            free, projection = center.quotient(rows, len(words))
            basis[position, degree, h] = [words[column] for column in free]
            for letter in range(4):
                prepend[position, degree, h, letter] = [
                    row[begins[letter]:ends[letter]] for row in projection]
            dimensions.append(len(free))
        component_dimensions.append({'degree': degree, 'start': position,
                                     'colors': list(colors),
                                     'dimensions': dimensions})
        report(f'ambient endpoint zero, degree {degree}: {dimensions}')
    assert [sum(record['dimensions']) for record in component_dimensions[:7]] == [
        4, 10, 20, 35, 56, 84, 120]
    assert component_dimensions[7]['dimensions'] == [43]
    return basis, image, sections, component_dimensions


def central_quadric(basis, image, sections, report):
    monomials = [(i, j) for i, j in combinations_with_replacement(range(5), 2)
                 if sections[i][0] == sections[j][0]]
    assert monomials == [(0, 0), (0, 1), (0, 2), (1, 1), (1, 2),
                         (2, 2), (3, 3), (3, 4), (4, 4)]
    products = []
    for i, j in monomials:
        coefficients = {}
        for first, coefficient in sections[i][1][0].items():
            for second, other in sections[j][1][0].items():
                word = first+second
                coefficients[word] = coefficients.get(word, ZERO)+coefficient*other
        vector = [ZERO]*len(basis[0, 8, 0])
        for word, coefficient in coefficients.items():
            if coefficient:
                for k, value in enumerate(image(0, word)):
                    if value:
                        vector[k] = vector[k]+coefficient*value
        products.append(vector)
    matrix = [list(row) for row in zip(*products)]
    free, kernel = center.quotient(matrix, len(monomials))
    assert len(free) == len(kernel) == 1
    coefficients = primitive_polynomials(kernel[0])
    relation = [center.RF(coefficient) for coefficient in coefficients]
    assert all(not sum_rf(a*b for a, b in zip(row, relation)) for row in matrix)
    assert [polynomial.degree() for polynomial in coefficients] == [
        11, 11, 11, 10, 10, 10, 10, 10, 10]
    quadratic = [[ZERO]*5 for _ in range(5)]
    two = center.RF(center.Poly([2]))
    for (i, j), coefficient in zip(monomials, relation):
        quadratic[i][j] = quadratic[j][i] = (coefficient if i == j
                                            else coefficient/two)
    det = determinant(quadratic)
    assert det and det.n.degree() == 52 and det.d.degree() == 0

    x = center.Poly([0, 1])
    f2 = 5565*x**2-8947*x+2386
    f4 = (16341087102480*x**4-88324036609914*x**3
          +176340392792109*x**2-154521025511676*x+50236382702270)
    expected = ((588*x-709)**2*(159*x-142)**2*f2**2*f4**2
                *(25*x-14)**4*(196*x-123)**4*(2*x-1)**4
                *(31164*x-36107)**4*(21*x-25)**4
                *(3*x-5)**8*(375*x-542)**8)
    assert det.n/det.n.leading_coefficient() == expected/expected.leading_coefficient()

    weights = [4, 2, -4, 1, -2, 1, 0, 0, 0]
    remaining = sum((polynomial*weight for polynomial, weight
                     in zip(coefficients, weights)), center.ZERO)
    common = remaining.gcd(coefficients[0])
    assert common/common.leading_coefficient() == (3*x-5)**2/9
    report('unique generic quadratic relation and rank-five determinant verified')
    return {
        'coefficient_order': 'constant term first',
        'monomials': monomials,
        'primitive_integer_polynomial_coefficients': [
            encode_polynomial(polynomial) for polynomial in coefficients],
        'coefficient_degrees': [polynomial.degree() for polynomial in coefficients],
        'coefficient_polynomial_gcd': '1',
        'coefficient_factors': [factor_record(polynomial) for polynomial in coefficients],
        'color_zero_product_rank_in_corner_zero': 8,
        'quadratic_matrix_rank': 5,
        'quadratic_determinant_numerator': factor_record(det.n),
        'quadratic_determinant_denominator': factor_record(det.d),
        'remaining_square_coefficients': {
            'four_centers_z0_plus_2z2_z1_plus_z2_z3_z4': factor_record(remaining),
            'four_centers_z1_z2_z3_z4': factor_record(coefficients[0]),
            'common_factor': str(common/common.leading_coefficient())},
        'scope': 'Exact identity q(z)e0=0 over QQ(t), with its ambient chart. '
            'Generic centrality and AS left-socle vanishing give q(z)=0. '
            'On valid specialization charts without assuming AS, centrality '
            'and the oriented four-cycle instead imply q(z)^2=0.'}


def full_center_pairings(report):
    center.reset_factors()
    rules = center.canonical_rules()
    for h, positions in center.center_sections():
        for position in range(4):
            rules[position].append((h, positions[position]))
    basis, image, dimensions = center.rational_function_paths(
        rules, 9, '0123', lambda n, values: report(
            f'full-center quotient degree {n}: {values}'))
    assert dimensions == [center.PROFILE]*4
    quotient_chart = center.exception_factors()
    records = []
    determinant_factors = set()
    for position in range(4):
        assert [len(basis[position, 4, h]) for h in range(4)] == [6, 8, 8, 8]
        assert [len(basis[position, 8, h]) for h in range(4)] == [1, 0, 0, 0]
        for h in range(4):
            words = basis[position, 4, h]
            matrix = [[image(position, first+second)[0]
                       for second in words] for first in words]
            assert all(not(matrix[i][j]-matrix[j][i])
                       for i in range(len(words)) for j in range(len(words)))
            det = determinant(matrix)
            assert det
            for factor, _ in det.n.factor()[1]:
                determinant_factors.add(str(factor/factor.leading_coefficient()))
            records.append({'position': position, 'color': h, 'size': len(words),
                            'symmetric': True,
                            'determinant_numerator': factor_record(det.n),
                            'determinant_denominator': factor_record(det.d)})
        report(f'corner {position}: symmetric nonsingular blocks of sizes 6,8,8,8')
    assert determinant_factors <= set(quotient_chart)
    return {
        'quotient_dimensions_through_nine': dimensions,
        'quotient_chart_exclusion_factors': quotient_chart,
        'corner_pairing_blocks': records,
        'additional_pairing_nonvanishing_factors': sorted(
            determinant_factors, key=lambda text: (len(text), text)),
        'scope': 'On the quotient chart, C>=9 is zero and the four-step corners '
            'have Hilbert function 1,30,1. On additionally avoiding the displayed '
            'pairing zeros, they are commutative Artin-Gorenstein algebras. '
            'A zero of a selected determinant outside its valid basis chart '
            'does not by itself certify an actual degeneration.'}


def compute_certificate(report=lambda _: None):
    """Regenerate every exact calculation and return a serializable certificate."""
    centrality = center.ambient_chart('0123', verify_centers=True)
    assert centrality['central_commutators_checked'] == 80
    report('canonical center formulas and all 80 generic commutators verified')
    basis, image, sections, components = ambient_eighth_corner(report)
    # These factors certify the ambient component, before the small
    # central-product elimination adds unnecessary factors of its own.
    ambient_chart = center.exception_factors()
    quadric = central_quadric(basis, image, sections, report)
    corner_records = full_center_pairings(report)
    return {
        'parameter': 't', 'field': 'QQ(t)',
        'central_formulas_sha256': hashlib.sha256(center.FORMULAS.read_bytes()).hexdigest(),
        'generic_central_commutators_checked': 80,
        'centrality_specialization': 'Use A5 flatness away from the input poles '
            'and 36107/31164, together with the displayed center-formula denominators.',
        'ambient_computed_components': components,
        'ambient_corner_chart_exclusion_factors': ambient_chart,
        'central_quadratic_relation': quadric,
        'full_center_quotient_corners': corner_records,
        'scope': 'Generic quadric-center and corner structures, with explicit '
            'sufficient specialization charts. The square-zero specialization '
            'lemma plus center finiteness gives GK dimension four on the ambient '
            'chart, using the independently known generic Hilbert lower bound. '
            'No all-parameter AS-locus assertion follows from this verifier.'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--certificate-json', type=Path)
    args = parser.parse_args()
    started = perf_counter()

    def report(message):
        print(f'{perf_counter()-started:.3f}s: {message}', flush=True)

    certificate = compute_certificate(report)
    canonical = json.dumps(certificate, sort_keys=True, separators=(',', ':'))
    digest = hashlib.sha256(canonical.encode()).hexdigest()
    if args.certificate_json:
        args.certificate_json.parent.mkdir(parents=True, exist_ok=True)
        args.certificate_json.write_text(json.dumps(certificate, indent=2, sort_keys=True)+'\n')
    print(json.dumps({'status': 'PASS', 'seconds': round(perf_counter()-started, 3),
                      'ambient_chart_factor_count': len(certificate[
                          'ambient_corner_chart_exclusion_factors']),
                      'quadric_rank': 5,
                      'quadric_coefficient_degrees': certificate[
                          'central_quadratic_relation']['coefficient_degrees'],
                      'corner_pairing_block_count': len(certificate[
                          'full_center_quotient_corners']['corner_pairing_blocks']),
                      'certificate_sha256': digest}, indent=2))


if __name__ == '__main__':
    main()
