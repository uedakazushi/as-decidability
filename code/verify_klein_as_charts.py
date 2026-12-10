"""Exact upper-bound charts for four quartic cuts of the Klein family.

A modular evaluation chooses independent relation rows.  Only those rows
are reduced over QQ(u); discarded rows need not be checked.  Every computed
space still surjects onto the actual quotient, because all retained rows
are consequences of its defining relations.  Thus the dimensions returned
here are certified upper bounds.  The separate central-cut theorem turns
the completed binomial profile into equalities and an AS certificate.

All nonzero minor and projection-denominator factors are tracked by the
previously audited verify_klein_full_center.quotient implementation.
No checkpoint or previously generated certificate is an input.
"""
import argparse
import hashlib
import json
from functools import cache, reduce
from itertools import product
from operator import xor
from pathlib import Path
from time import perf_counter

import verify_klein_full_center as full

PROFILE = [1, 4, 10, 20, 31, 40, 44, 40, 31, 20, 10, 4, 1, 0]
DEFAULT_SELECTION = (0, 0)
ONE, ZERO = full.ONE, full.ZERO


def _lcm(a, b):
    return a*(b//a.gcd(b))


def _normalize_vector(numerators, denominator):
    common = denominator
    for value in numerators:
        if value:
            common = common.gcd(value)
        if common.degree() == 0:
            break
    if common.degree() > 0:
        numerators = [value//common for value in numerators]
        denominator = denominator//common
    scale = denominator.leading_coefficient()
    return [value/scale for value in numerators], denominator/scale


def _common_matrix(matrix):
    denominator = ONE
    for row in matrix:
        for value in row:
            if value:
                denominator = _lcm(denominator, value.d)
    return [[value.n*(denominator//value.d) for value in row]
            for row in matrix], denominator


def colored_profile():
    """Target dimensions; each is subsequently certified as an upper bound.

The quadratic dual has color dimensions (2,2,1,1) in degree two;
ordinary polynomial-variable colors would give a different color profile.
Only the independently checked total PROFILE enters the AS theorem.
"""
    result = [[1,0,0,0], [1,1,1,1], [2,2,3,3], [5,5,5,5],
              [7,8,8,8], [10,10,10,10], [12,12,10,10], [10,10,10,10],
              [7,8,8,8], [5,5,5,5], [2,2,3,3], [1,1,1,1],
              [1,0,0,0], [0,0,0,0]]
    assert [sum(row) for row in result] == PROFILE
    return result


def _evaluate(polynomial, value, prime):
    result = 0
    for coefficient in reversed(polynomial.coeffs()):
        result = (result*value + int(coefficient.numerator)*
                  pow(int(coefficient.denominator), -1, prime)) % prime
    return result


def _select_rows(rows, needed):
    """Choose independent polynomial numerator rows; exact reduction follows.

Each row supplied here has a common denominator.  Its numerator rows may
be evaluated even where that denominator vanishes: the modular calculation
is only a heuristic for independence over QQ(u), not a fiber assertion.
The subsequent exact computation certifies every selected minor.
"""
    if needed == 0:
        return [], {'prime': 1009, 'evaluation': 2, 'pivot_columns': []}
    for prime in [1009, 1013, 1019]:
        for value in [2, 3, 4, 6, 7, 8, 9, 10, 11, 12]:
            selected, pivots, reduced = [], [], []
            try:
                for index, original in enumerate(rows):
                    row = [_evaluate(entry.n, value, prime) if entry else 0
                           for entry in original]
                    for pivot, previous in zip(pivots, reduced):
                        coefficient = row[pivot]
                        if coefficient:
                            row = [(a-coefficient*b) % prime
                                   for a, b in zip(row, previous)]
                    pivot = next((j for j, coefficient in enumerate(row)
                                  if coefficient), None)
                    if pivot is None:
                        continue
                    inverse = pow(row[pivot], -1, prime)
                    row = [coefficient*inverse % prime for coefficient in row]
                    selected.append(index)
                    pivots.append(pivot)
                    reduced.append(row)
                    if len(selected) == needed:
                        return selected, {'prime': prime, 'evaluation': value,
                                          'pivot_columns': pivots}
            except ValueError:
                # A rational coefficient denominator is zero in this field.
                continue
    raise AssertionError(('Insufficient independently selectable rows', needed))


def four_center_chart(order='0123', selection=DEFAULT_SELECTION, report=None):
    """Certify upper bounds through 13 for z0+a*z2,z1+b*z2,z3,z4.

``selection`` is the integer pair ``(a,b)``.  The five z_i are the tracked
central sections, in their maintained order.  ``report`` may receive each
completed degree and its four upper bounds.  Calls are sequential because
the reused factor recorder is module-global.
"""
    letters = list(map(int, order))
    assert sorted(letters) == [0, 1, 2, 3]
    assert len(selection) == 2 and all(isinstance(x, int) for x in selection)
    full.reset_factors()
    old_record = full.record
    full.record = lambda polynomial: None  # unused coarse diagnostics only
    try:
        rules = full.canonical_rules()
        five = full.center_sections()
        chosen = []
        for j, weight in enumerate(selection):
            positions = []
            multiplier = full.RF(full.Poly([weight]))
            for p in range(4):
                current = {word: five[j][1][p].get(word, full.ZERO_RF) +
                           multiplier*five[2][1][p].get(word, full.ZERO_RF)
                           for word in sorted(set(five[j][1][p]) |
                                              set(five[2][1][p]))}
                positions.append({word: coefficient for word, coefficient
                                  in current.items() if coefficient})
            chosen.append((0, positions))
        chosen.extend(five[3:])
        for h, positions in chosen:
            for p, part in enumerate(positions):
                rules[p].append((h, part))
        expected = colored_profile()
        basis = {(p, 0, h): [()] if h == 0 else []
                 for p, h in product(range(4), repeat=2)}
        prepend, matrices, selections = {}, {}, []

        @cache
        def image(p, word):
            if not word:
                return [ONE], ONE
            h = reduce(xor, word, 0)
            tail, tail_denominator = image((p+1) % 4, word[1:])
            key = p, len(word), h, word[0]
            if key not in matrices:
                matrices[key] = _common_matrix(prepend[key])
            matrix, denominator = matrices[key]
            numerators = []
            for row in matrix:
                value = ZERO
                for a, b in zip(row, tail):
                    if a and b:
                        value = value+a*b
                numerators.append(value)
            return _normalize_vector(numerators, denominator*tail_denominator)

        for degree in range(1, len(PROFILE)):
            for p, h in product(range(4), repeat=2):
                words = [(letter,)+word for letter in letters
                         for word in basis[(p+1) % 4, degree-1, h ^ letter]]
                begins, ends, offset = {}, {}, 0
                for letter in letters:
                    begins[letter] = offset
                    offset += len(basis[(p+1) % 4, degree-1, h ^ letter])
                    ends[letter] = offset
                rows = []
                for g, relation in rules[p]:
                    length = len(next(iter(relation)))
                    if degree < length:
                        continue
                    for tail in basis[(p+length) % 4, degree-length, g ^ h]:
                        terms, denominator = [], ONE
                        for term, coefficient in relation.items():
                            numerators, term_denominator = image(
                                (p+1) % 4, term[1:]+tail)
                            numerators, term_denominator = _normalize_vector(
                                [coefficient.n*x for x in numerators],
                                coefficient.d*term_denominator)
                            terms.append((begins[term[0]], numerators,
                                          term_denominator))
                            denominator = _lcm(denominator, term_denominator)
                        numerators = [ZERO]*len(words)
                        for address, term, term_denominator in terms:
                            multiplier = denominator//term_denominator
                            for j, value in enumerate(term):
                                if value:
                                    numerators[address+j] = (
                                        numerators[address+j]+value*multiplier)
                        rows.append([full.RF(value, denominator, False)
                                     for value in numerators])
                needed = len(words)-expected[degree][h]
                assert needed >= 0
                selected, modular = _select_rows(rows, needed)
                free, projection = full.quotient(
                    [rows[index] for index in selected], len(words))
                assert len(free) == expected[degree][h]
                basis[p, degree, h] = [words[index] for index in free]
                for letter in range(4):
                    prepend[p, degree, h, letter] = [
                        row[begins[letter]:ends[letter]] for row in projection]
                selections.append({'degree': degree, 'start': p, 'color': h,
                                   'columns': len(words), 'relation_rows': len(rows),
                                   'selected_rows': selected, **modular})
            if report:
                report(degree, [sum(len(basis[p, degree, h]) for h in range(4))
                                for p in range(4)])
        dimensions = [[sum(len(basis[p, degree, h]) for h in range(4))
                       for degree in range(len(PROFILE))] for p in range(4)]
        assert dimensions == [PROFILE]*4
        return {'order': order, 'selection': list(selection),
                'dimensions': dimensions, 'dimension_status': 'upper bounds',
                'colored_profile': expected, 'row_selections': selections,
                'exception_factors': full.exception_factors()}
    finally:
        full.record = old_record


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--order', default='0123')
    parser.add_argument('--selection', nargs=2, type=int, default=DEFAULT_SELECTION)
    parser.add_argument('--certificate-json', type=Path)
    args = parser.parse_args()
    begin = perf_counter()

    def report(degree, dimensions):
        print(f'{perf_counter()-begin:.2f}s: degree {degree}, '
              f'upper bounds {dimensions}', flush=True)

    chart = four_center_chart(args.order, args.selection, report)
    certificate = {'parameter': 'u', 'coefficient_field': 'QQ(u)',
                   'central_formulas_sha256': hashlib.sha256(
                       full.FORMULAS.read_bytes()).hexdigest(),
                   'four_center_upper_bound_chart': chart,
                   'scope': 'Exact selected-relation reductions and all required '
                            'minor/projection-denominator factors. Centrality and '
                            'the AS conclusion use the separate verified theorems.'}
    canonical = json.dumps(certificate, sort_keys=True, separators=(',', ':'))
    digest = hashlib.sha256(canonical.encode()).hexdigest()
    if args.certificate_json:
        args.certificate_json.parent.mkdir(parents=True, exist_ok=True)
        args.certificate_json.write_text(json.dumps(certificate, indent=2)+'\n')
    print(json.dumps({'status': 'PASS', 'seconds': round(perf_counter()-begin, 3),
                      'sha256': digest,
                      'exception_factor_count': len(chart['exception_factors'])}))


if __name__ == '__main__':
    main()
