#!/usr/bin/env python3
"""All-parameter low-degree flatness for the Klein curve (v0.13).

2026-12-10.  Over QQ[t,1/((3t-5)(159t-142))], compute every component of
the quadratic dual through degree five using polynomial Smith transforms.
The certificate contains the full matrices M,S,T,D with D=S*M*T, their
unimodularity checks, quotient projections, and Frobenius determinants.

For A through degree five, three independently regenerated rational
monomial charts are combined.  Four rational chart exceptions and one
irreducible quadratic are repaired by exact finite-field rank certificates.
The only actual low-degree nonflat point is 36107/31164, whose dimensions
are also computed directly over QQ.  The ambient-chart helper is imported
without reading central formulas or assuming any central-quotient theorem.

Dependencies: SymPy, python-flint, and NumPy through the existing helpers.
"""
import argparse
from contextlib import redirect_stdout
from functools import cache
import hashlib
import io
from itertools import product
import json
from math import comb
from pathlib import Path
from time import perf_counter

import sympy as sp
from sympy.polys.matrices import DomainMatrix
from sympy.polys.matrices.normalforms import smith_normal_decomp

import verify_klein_boundary as boundary
from verify_klein_family import family_input
from verify_klein_full_center import ambient_chart


t = sp.Symbol('t')
R = sp.QQ.poly_ring(t)
INPUT_UNITS = [R.from_sympy(t-sp.Rational(5, 3)),
               R.from_sympy(t-sp.Rational(142, 159))]
STAR = sp.Rational(36107, 31164)
LATE_POINTS = [sp.Rational(1, 2), sp.Rational(14, 25),
               sp.Rational(4, 3), sp.Rational(25, 21)]


@cache
def factors_off_input(polynomial):
    """Remove precisely the two irreducibles inverted in the input ring."""
    assert polynomial
    for unit in INPUT_UNITS:
        while True:
            quotient, remainder = R.div(polynomial, unit)
            if remainder:
                break
            polynomial = quotient
    if polynomial.degree() <= 0:
        return []
    return [(str(factor.as_expr()), int(exponent))
            for factor, exponent in sp.factor_list(
                sp.Poly(R.to_sympy(polynomial), t, domain=sp.QQ).monic())[1]]


def encode(matrix):
    return {'shape': list(matrix.shape),
            'entries': [[str(R.to_sympy(entry)) for entry in row]
                        for row in matrix.to_list()]}


def universal_dual(relations):
    """An annihilator basis using a parameter-independent relation minor."""
    pivots = [4*(j ^ h)+j for h, columns in
              [(0, [2, 3]), (1, [2, 3]), (2, [0]), (3, [0])]
              for j in columns]
    free = [i for i in range(16) if i not in pivots]
    answer, determinants = [], []
    for part in relations:
        matrix = sp.Matrix([row for _, row in part])
        pivot = matrix[:, pivots]
        determinant = sp.cancel(pivot.det())
        assert determinant and not determinant.has(t)
        determinants.append(str(determinant))
        inverse = pivot.inv()
        current = []
        for j in free:
            vector = sp.zeros(16, 1)
            vector[j] = 1
            coefficients = -inverse*matrix[:, j]
            for i, value in zip(pivots, coefficients):
                vector[i] = sp.cancel(value)
            assert all(sp.cancel(value) == 0 for value in matrix*vector)
            colors = {i//4 ^ i % 4 for i, value in enumerate(vector) if value}
            assert len(colors) == 1
            current.append((colors.pop(), list(vector)))
        answer.append(current)
    return answer, {'pivot_columns': pivots,
                    'constant_relation_minor_determinants': determinants}


class PolynomialDual:
    """Actual free E-components over the input ring, in Smith bases."""

    def __init__(self, relations):
        self.relations, self.clearing = [], []
        for part in relations:
            current, denominators = [], []
            for h, row in part:
                denominator = sp.Poly(1, t, domain=sp.QQ)
                for value in row:
                    denominator = sp.lcm(denominator, sp.Poly(
                        sp.denom(sp.cancel(value)), t, domain=sp.QQ))
                denominator = denominator.monic().as_expr()
                assert not factors_off_input(R.from_sympy(denominator))
                current.append((h, [R.from_sympy(sp.cancel(denominator*value))
                                    for value in row]))
                denominators.append(str(denominator))
            self.relations.append(current)
            self.clearing.append(denominators)
        self.dims = {(p, 0, h): int(h == 0) for p, h in product(range(4), repeat=2)}
        self.prepend, self.lifts, self.offsets, self.records = {}, {}, {}, []

    def run(self):
        for n in range(1, 6):
            for p, h in product(range(4), repeat=2):
                sizes = [self.dims[(p+1) % 4, n-1, h ^ i] for i in range(4)]
                offsets = [sum(sizes[:i]) for i in range(5)]
                columns = offsets[-1]
                rows = []
                if n >= 2:
                    for g, relation in self.relations[p]:
                        for tail in range(self.dims[(p+2) % 4, n-2, h ^ g]):
                            row = [R.zero]*columns
                            for address, coefficient in enumerate(relation):
                                if not coefficient:
                                    continue
                                i, j = divmod(address, 4)
                                matrix = self.prepend[(p+1) % 4, n-1, h ^ i, j].to_list()
                                for k, entry in enumerate(matrix):
                                    row[offsets[i]+k] += coefficient*entry[tail]
                            rows.append(row)
                record = {'degree': n, 'start': p, 'color': h}
                if rows and columns:
                    matrix = DomainMatrix(rows, (len(rows), columns), R)
                    diagonal, left, right = smith_normal_decomp(matrix)
                    assert (diagonal-left*matrix*right).is_zero_matrix
                    entries = [diagonal[i, i].element
                               for i in range(min(diagonal.shape))]
                    rank = sum(bool(entry) for entry in entries)
                    assert all(entries[i] for i in range(rank))
                    assert all(not entry for entry in entries[rank:])
                    assert all(not factors_off_input(entry) for entry in entries[:rank])
                    left_det, right_det = left.det(), right.det()
                    assert left_det and left_det.degree() == 0
                    assert right_det and right_det.degree() == 0
                    projection = right.transpose().extract(
                        range(rank, columns), range(columns))
                    assert (matrix*projection.transpose()).is_zero_matrix
                    inverse, denominator = right.inv_den()
                    assert denominator and denominator.degree() == 0
                    inverse = inverse.scalarmul(R.exquo(R.one, denominator))
                    assert (right*inverse-DomainMatrix.eye(columns, R)).is_zero_matrix
                    lift = inverse.transpose().extract(
                        range(columns), range(rank, columns))
                    assert (projection*lift-DomainMatrix.eye(columns-rank, R)).is_zero_matrix
                    record.update({'relation_matrix': encode(matrix),
                                   'left_unimodular': encode(left),
                                   'right_unimodular': encode(right),
                                   'diagonal': encode(diagonal),
                                   'left_determinant': str(R.to_sympy(left_det)),
                                   'right_determinant': str(R.to_sympy(right_det)),
                                   'quotient_projection': encode(projection),
                                   'basis_lift': encode(lift)})
                else:
                    rank = 0
                    projection = DomainMatrix.eye(columns, R)
                    lift = projection
                self.dims[p, n, h] = columns-rank
                self.offsets[p, n, h] = offsets
                self.lifts[p, n, h] = lift.to_list()
                for i in range(4):
                    self.prepend[p, n, h, i] = projection.extract(
                        range(columns-rank), range(offsets[i], offsets[i+1]))
                record['free_rank'] = columns-rank
                self.records.append(record)
        assert [[sum(self.dims[p, n, h] for h in range(4))
                 for n in range(6)] for p in range(4)] == [[1, 4, 6, 4, 1, 0]]*4

    @cache
    def representatives(self, p, n, h):
        if n == 0:
            return [{(): R.one}] if h == 0 else []
        result = [{} for _ in range(self.dims[p, n, h])]
        lift = self.lifts[p, n, h]
        for letter in range(4):
            tails = self.representatives((p+1) % 4, n-1, h ^ letter)
            for k, tail in enumerate(tails):
                for j in range(len(result)):
                    coefficient = lift[self.offsets[p, n, h][letter]+k][j]
                    if coefficient:
                        for word, value in tail.items():
                            new_word = (letter,)+word
                            result[j][new_word] = result[j].get(new_word, R.zero)+coefficient*value
        return result

    @cache
    def image(self, p, word):
        if not word:
            return [R.one]
        h = boundary.color(word)
        tail = self.image((p+1) % 4, word[1:])
        return [sum((a*b for a, b in zip(row, tail)), R.zero)
                for row in self.prepend[p, len(word), h, word[0]].to_list()]

    def frobenius(self):
        records = []
        for p in range(4):
            for r in range(5):
                for h in range(4):
                    left = self.representatives(p, r, h)
                    right = self.representatives((p+r) % 4, 4-r, h)
                    assert len(left) == len(right)
                    if not left:
                        continue
                    entries = []
                    for first in left:
                        row = []
                        for second in right:
                            value = R.zero
                            for a, coefficient_a in first.items():
                                for b, coefficient_b in second.items():
                                    output = self.image(p, a+b)
                                    assert len(output) == 1
                                    value += coefficient_a*coefficient_b*output[0]
                            row.append(value)
                        entries.append(row)
                    matrix = DomainMatrix(entries, (len(left), len(right)), R)
                    determinant = matrix.det()
                    assert determinant and not factors_off_input(determinant)
                    records.append({'start': p, 'degree': r, 'color': h,
                                    'matrix': encode(matrix),
                                    'determinant': str(R.to_sympy(determinant))})
        return records


def normalize_factors(chart):
    return [sp.Poly(sp.sympify(text.replace('^', '**'), locals={'x': t}),
                    t, domain=sp.QQ).monic()
            for text in chart['exception_factors']]


def modular_repair(value, prime=1009):
    relations = boundary.modular_relations_at(value, prime)
    with redirect_stdout(io.StringIO()):
        _, _, dimensions = boundary.point.modular_paths(
            boundary.modular_rules(relations), 5, prime, 'A')
    assert dimensions == [[comb(n+3, 3) for n in range(6)]]*4
    return {'residue_or_rational_input': str(value), 'prime': prime,
            'dimensions_through_five': dimensions}


def ambient_flatness():
    charts = []
    products = []
    for order in ['0123', '3210', '2013']:
        chart = ambient_chart(order, verify_centers=False)
        assert chart['dimensions'] == [[comb(n+3, 3) for n in range(6)]]*4
        factors = normalize_factors(chart)
        products.append(sp.prod(factor.as_expr() for factor in factors))
        charts.append({'order': order, 'dimensions': chart['dimensions'],
                       'exception_factors': [str(factor.as_expr()) for factor in factors]})
    common = sp.Poly(products[0], t, domain=sp.QQ)
    for polynomial in products[1:]:
        common = sp.gcd(common, sp.Poly(polynomial, t, domain=sp.QQ))
    quadratic = sp.Poly(44100*t**2-112731*t+71278, t, domain=sp.QQ)
    assert quadratic.is_irreducible
    linear_points = LATE_POINTS+[STAR, sp.Rational(5, 3), sp.Rational(142, 159)]
    expected = sp.Poly(sp.prod(t-value for value in linear_points)
                       *quadratic.as_expr(), t, domain=sp.QQ).monic()
    assert common.monic() == expected
    rational_repairs = [modular_repair(value) for value in LATE_POINTS]
    prime, root = 1009, 342
    assert int(quadratic.eval(root)) % prime == 0
    assert (3*root-5)*(159*root-142) % prime
    algebraic_repair = modular_repair(sp.Rational(root), prime)
    algebraic_repair['primitive_irreducible_polynomial'] = str(quadratic.as_expr())
    _, relations = boundary.input_at(STAR)
    basis, _ = boundary.point.paths(relations, 5)
    at_star = boundary.dimensions(basis, 5)
    assert at_star == [[1, 4, 10, 20, 36, 68]]*4
    return {'charts': charts, 'common_chart_obstruction': str(common.monic().as_expr()),
            'repaired_rational_points': rational_repairs,
            'repaired_irreducible_quadratic': algebraic_repair,
            'actual_nonflat_parameter': str(STAR),
            'dimensions_at_actual_nonflat_parameter_QQ': at_star,
            'scope': 'The chart minors give free components on their union. '
                'The modular repairs lift ranks at the omitted characteristic-zero points. '
                'Thus A through degree three is free on the input domain, and through '
                'degree five is free after additionally removing the displayed star point.'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--certificate-json', type=Path)
    args = parser.parse_args()
    started = perf_counter()
    _, relations, _ = family_input(t)
    dual, initial = universal_dual(relations)
    model = PolynomialDual(dual)
    model.run()
    pairings = model.frobenius()
    print(f'{perf_counter()-started:.2f}s: global dual flatness and all Frobenius pairings PASS', flush=True)
    ambient = ambient_flatness()
    print(f'{perf_counter()-started:.2f}s: exact A<=5 flatness locus PASS', flush=True)
    certificate = {'parameter': 't', 'input_poles': ['5/3', '142/159'],
                   'dual_relation_basis': initial,
                   'dual_relation_denominator_clearings': model.clearing,
                   'dual_smith_components': model.records,
                   'dual_frobenius_pairings': pairings,
                   'ambient_flatness': ambient,
                   'scope': 'All E components through degree five and the Frobenius pairings '
                       'are certified over the localized polynomial ring itself. '
                       'The A flatness statement is over the complete input domain with '
                       'exactly one exceptional parameter in degrees four and five. '
                       'No all-degree Koszul or AS claim follows from these low-degree checks alone.'}
    canonical = json.dumps(certificate, sort_keys=True, separators=(',', ':'))
    digest = hashlib.sha256(canonical.encode()).hexdigest()
    if args.certificate_json:
        args.certificate_json.parent.mkdir(parents=True, exist_ok=True)
        args.certificate_json.write_text(json.dumps(certificate, indent=2, sort_keys=True)+'\n')
    print(json.dumps({'status': 'PASS', 'seconds': round(perf_counter()-started, 3),
                      'global_E_dimensions': [1, 4, 6, 4, 1, 0],
                      'A_nonflat_point_through_five': str(STAR),
                      'certificate_sha256': digest}, indent=2))


if __name__ == '__main__':
    main()
