#!/usr/bin/env python3
"""Exact one-variable rank covers for Klein boundary recognition.

Every rank witness is an actual minor.  Their gcd, after deleting only
units of the declared localization, is one.  Generic row membership is
specialization-safe because the source matrix has globally constant rank:
the augmented rank has the same upper bound as a polynomial identity.
No AS fiber or precomputed output is an input.

as-decidability, 2026-12-11 / v0.23.
"""

from itertools import combinations, product
from random import Random

import sympy as sp

from klein_normal_open_inputs import FactorRecorder
from verify_klein_bivariate_boundary import primitive_pencil
import verify_klein_bivariate_geometry as geometry
import verify_klein_normal_pencil as normal
from verify_klein_bivariate_dual import cyclic_tensors
from verify_klein_bivariate_graph_locus import polynomial_color_blocks
from verify_klein_bivariate_normal_locus import (
    cubic_relation_block, form_vector, shifted_form,
)


PAIRS = tuple(product(range(4), repeat=2))
TRIPLES = tuple(product(range(4), repeat=3))
QUADRUPLES = tuple(product(range(4), repeat=4))


class LineLocalization:
    def __init__(self, parameter, delta, base_point=2):
        self.parameter = parameter
        self.parameters = (parameter,)
        self.field = sp.QQ.frac_field(parameter)
        self.delta = sp.Poly(delta, parameter, domain=sp.QQ).sqf_part().monic().as_expr()
        self.factors = [f.monic() for f, _ in sp.factor_list(
            sp.Poly(self.delta, parameter, domain=sp.QQ))[1]]
        self.base_point = sp.Rational(base_point)
        assert self.delta.subs(parameter, self.base_point) != 0

    def strip_units(self, expression):
        polynomial = sp.Poly(expression, self.parameter, domain=sp.QQ)
        assert not polynomial.is_zero
        original = polynomial
        powers = []
        for factor in self.factors:
            power = 0
            while polynomial.rem(factor).is_zero:
                polynomial = polynomial.exquo(factor)
                power += 1
            powers.append(power)
        scalar = polynomial.LC()
        remaining = polynomial.monic()
        recovered = remaining.mul_ground(scalar)
        for factor, power in zip(self.factors, powers):
            recovered *= factor**power
        assert recovered == original
        return remaining.as_expr(), {'rational_unit': str(scalar),
                                    'delta_factor_powers': powers}

    def assert_unit(self, expression):
        remainder, certificate = self.strip_units(expression)
        assert remainder == 1, (expression, remainder)
        return certificate

    def simplify_rows(self, matrix):
        rows, known = [], set()
        for row in matrix.tolist():
            if not any(row):
                continue
            values = [sp.cancel(v) for v in row]
            denominator = sp.lcm([sp.denom(v) for v in values])
            self.assert_unit(denominator)
            values = [sp.cancel(v*denominator) for v in values]
            common = sp.gcd_list(values)
            residual, _ = self.strip_units(common)
            unit = sp.cancel(common/residual)
            self.assert_unit(unit)
            values = [sp.cancel(v/unit) for v in values]
            leading = next(v for v in values if v)
            scalar = sp.Poly(leading, self.parameter, domain=sp.QQ).LC()
            row = tuple(sp.expand(v/scalar) for v in values)
            if row not in known:
                known.add(row)
                rows.append(row)
        return sp.Matrix(rows) if rows else sp.zeros(0, matrix.cols)

    def rank_cover(self, matrix, rank, label):
        matrix = self.simplify_rows(matrix)
        assert matrix.to_DM().convert_to(self.field).rank() == rank, label
        base = matrix.subs(self.parameter, self.base_point)
        assert base.to_DM().rank() == rank, label
        records, gcd = [], sp.Integer(0)
        for seed in range(64):
            rows, cols = list(range(matrix.rows)), list(range(matrix.cols))
            if seed:
                rng = Random(seed)
                rng.shuffle(rows)
                rng.shuffle(cols)
            # Random charts are only an initial convenience.  A residual
            # irreducible gcd factor is removed by choosing pivots over its
            # exact residue field; a true rank drop is reported explicitly.
            residual_factor = None
            selection_point = self.base_point
            selection_field = sp.QQ
            if seed >= 4:
                residual_factor = sp.factor_list(
                    sp.Poly(gcd, self.parameter, domain=sp.QQ))[1][0][0].monic()
                if residual_factor.degree() == 1:
                    selection_point = -residual_factor.TC()/residual_factor.LC()
                else:
                    selection_point = sp.CRootOf(residual_factor.as_expr(), 0)
                    selection_field = sp.QQ.algebraic_field(selection_point)
                evaluated = matrix.subs(self.parameter, selection_point)
            else:
                evaluated = base
            evaluated_dm = evaluated.to_DM().convert_to(selection_field)
            selected = evaluated_dm.extract(rows, cols)
            assert selected.rank() == rank, (label, 'rank drop at', residual_factor)
            cc = [cols[j] for j in selected.rref()[1][:rank]]
            rr = [rows[j] for j in evaluated_dm.extract(rows, cc).transpose().rref()[1][:rank]]
            assert len(rr) == len(cc) == rank
            determinant = self.field.to_sympy(
                matrix[rr, cc].to_DM().convert_to(self.field).det())
            determinant = sp.factor(determinant)
            remainder, removed = self.strip_units(determinant)
            if residual_factor is not None:
                assert not sp.Poly(remainder, self.parameter, domain=sp.QQ).rem(residual_factor).is_zero
            gcd = sp.Poly(sp.gcd(gcd, remainder), self.parameter, domain=sp.QQ).monic().as_expr()
            records.append({'seed': seed, 'rows': rr, 'columns': cc,
                            'selection_point': str(selection_point),
                            'residual_factor_for_selection': (str(residual_factor.as_expr())
                                if residual_factor is not None else None),
                            'determinant': str(determinant),
                            'unit_factorization': removed,
                            'residual': str(remainder), 'residual_gcd': str(gcd)})
            if gcd == 1:
                return {'label': label, 'matrix_shape_after_unit_operations': list(matrix.shape),
                        'rank': rank, 'minors': records,
                        'localized_minor_ideal': 'unit ideal'}
        raise AssertionError(('rank cover failed', label, rank, gcd))


def saturated_pencil(pencil, parameter):
    """Saturate a two-row QQ[s] lattice inside its fraction-field row space."""
    matrix = sp.Matrix(primitive_pencil(pencil, parameter))
    steps = []
    for _ in range(32):
        minors = [sp.factor(matrix[:, list(pair)].det()) for pair in combinations(range(4), 2)]
        gcd = sp.Poly(sp.gcd_list(minors), parameter, domain=sp.QQ).monic()
        if gcd.degree() == 0:
            return matrix.tolist(), steps
        factor = sp.factor_list(gcd)[1][0][0].monic()
        first = [sp.Poly(v, parameter, domain=sp.QQ).rem(factor) for v in matrix.row(0)]
        second = [sp.Poly(v, parameter, domain=sp.QQ).rem(factor) for v in matrix.row(1)]
        if not any(first):
            matrix[0, :] = sp.Matrix([[sp.Poly(v, parameter, domain=sp.QQ).exquo(factor).as_expr()
                                      for v in matrix.row(0)]])
            steps.append({'factor': str(factor.as_expr()), 'operation': 'divide row 0'})
        elif not any(second):
            matrix[1, :] = sp.Matrix([[sp.Poly(v, parameter, domain=sp.QQ).exquo(factor).as_expr()
                                      for v in matrix.row(1)]])
            steps.append({'factor': str(factor.as_expr()), 'operation': 'divide row 1'})
        else:
            j = next(j for j, value in enumerate(first) if value)
            scalar = (second[j]*sp.invert(first[j], factor)).rem(factor).as_expr()
            row = [sp.Poly(b-scalar*a, parameter, domain=sp.QQ).exquo(factor).as_expr()
                   for a, b in zip(matrix.row(0), matrix.row(1))]
            matrix[1, :] = sp.Matrix([row])
            steps.append({'factor': str(factor.as_expr()),
                          'operation': 'row1=(row1-scalar*row0)/factor',
                          'scalar': str(scalar)})
    raise AssertionError('pencil saturation failed to terminate')


def membership(matrix, vectors, field):
    """Check all coordinates against a generic annihilator; rank cover is separate."""
    kernel = matrix.to_DM().convert_to(field).nullspace()
    vectors = sp.Matrix.vstack(*vectors)
    assert (vectors.to_DM().convert_to(field)*kernel.transpose()).is_zero_matrix
    return {'vector_count': vectors.rows,
            'generic_augmented_rank_equals_source_rank': True,
            'all_coordinates_checked': True}


def compute_line_locus(parameter, tensor, families, delta, base_point=2, report=lambda _: None):
    loc = LineLocalization(parameter, delta, base_point)
    for family in families:
        for component in family:
            for value in component.values():
                loc.assert_unit(sp.denom(sp.cancel(value)))
    recorder = FactorRecorder(parameter, base_point=base_point)
    gram = sp.Matrix(16, 16, list(tensor))
    flip = [4*b+a for a, b in PAIRS]
    relations, source_records = [], []
    # These are choices of source columns only.  The actual determinant and
    # complete expansion of all original columns are recomputed on the line.
    addresses = (
        ([0,1,3,4,5,7], [0,1,2,4,5,6]),
        ([0,1,2,3,4,5], [0,1,2,4,5,6]),
        ([0,1,2,4,5,6], [0,1,3,4,5,7]),
        ([0,1,2,3,4,5], [0,1,3,4,5,7]),
    )
    for p, matrix in enumerate((gram, gram[flip, :], gram.T, gram.T[flip, :])):
        rr, cc = addresses[p]
        frame = matrix[:, cc]
        minor = frame[rr, :].to_DM().convert_to(loc.field)
        determinant = loc.field.to_sympy(minor.det())
        num, den = sp.fraction(sp.cancel(determinant))
        loc.assert_unit(num)
        loc.assert_unit(den)
        coefficients = minor.inv()*matrix[rr, :].to_DM().convert_to(loc.field)
        assert (frame.to_DM().convert_to(loc.field)*coefficients
                - matrix.to_DM().convert_to(loc.field)).is_zero_matrix
        for value in list(matrix)+list(coefficients.to_Matrix()):
            loc.assert_unit(sp.denom(sp.cancel(value)))
        component = []
        for row in frame.T.tolist():
            colors = {a^b for (a,b), value in zip(PAIRS,row) if value}
            assert len(colors) == 1
            component.append((next(iter(colors)), row))
        record = {'position': p, 'rows': rr, 'columns': cc,
                  'actual_minor': str(sp.factor(determinant)),
                  'all_original_columns_expanded': True,
                  'all_expansion_denominators_are_units': True}
        relations.append(component)
        source_records.append(record)
    relations = geometry.polynomial_relation_rows(relations, (parameter,), recorder)
    for factor in recorder.certificate()['excluded_factors']:
        loc.assert_unit(sp.sympify(factor))
    source_matrices = [sp.Matrix([row for _, row in component]) for component in relations]
    source_ranks = [loc.rank_cover(matrix, 6, f'source {p}') for p, matrix in enumerate(source_matrices)]
    cubic, cubic_ranks = {}, []
    for p, color in product(range(4), repeat=2):
        words, matrix = cubic_relation_block(relations, p, color)
        cubic[p, color] = words, matrix
        cubic_ranks.append(loc.rank_cover(matrix, 11, f'cubic {p}/{color}'))
    relation_shift, normal_shift, normality = [], [], []
    for p in range(4):
        target = source_matrices[(p+2) % 4]
        vectors = [form_vector(shifted_form(dict(zip(PAIRS, row)), p), PAIRS)
                   for _, row in relations[p]]
        relation_shift.append(membership(target, vectors, loc.field))
        vectors = [form_vector(shifted_form(family[p], p), PAIRS)
                   - form_vector(family[(p+2) % 4], PAIRS) for family in families]
        normal_shift.append(membership(target, vectors, loc.field))
        for index, family in enumerate(families):
            for letter in range(4):
                form = {}
                for word, value in family[(p+1) % 4].items():
                    form[(letter,)+word] = form.get((letter,)+word, 0)+value
                for word, value in family[p].items():
                    address = word+(letter ^ (p % 2),)
                    form[address] = form.get(address, 0)-value
                form = {word: sp.expand(v) for word, v in form.items() if sp.expand(v)}
                colors = {a^b^c for a,b,c in form}
                assert len(colors) <= 1
                color = next(iter(colors)) if colors else 0
                words, matrix = cubic[p, color]
                row = membership(matrix, [form_vector(form, words)], loc.field)
                row.update({'position': p, 'family': index, 'letter': letter})
                normality.append(row)
    report('all source/cubic ranks and normality identities hold on the declared line open')

    quotient = relations
    for family in families:
        quotient = normal.add_quadratic_family(quotient, family)
    quotient = geometry.polynomial_relation_rows(quotient, (parameter,), recorder)
    for factor in recorder.certificate()['excluded_factors']:
        loc.assert_unit(sp.sympify(factor))
    quotient_ranks = [loc.rank_cover(sp.Matrix([row for _, row in component]), 8, f'quotient {p}')
                      for p, component in enumerate(quotient)]
    quartics = {(p, side): geometry.minor_coefficients(
        geometry.evaluation_data(quotient[p], (parameter,), side), 4, (parameter,))
        for p, side in product(range(4), range(2))}
    pencils, pencil_records = [], []
    for p in range(4):
        pencil, saturation = saturated_pencil(
            geometry.diagonal_quadrics(quartics[p, 0], (parameter,)), parameter)
        matrix = sp.Matrix(pencil)
        minors = []
        zero_pairs = []
        for pair in combinations(range(4), 2):
            determinant = sp.factor(matrix[:, list(pair)].det())
            minors.append({'columns': list(pair), 'determinant': str(determinant)})
            if determinant:
                loc.assert_unit(determinant)
            else:
                zero_pairs.append(list(pair))
        assert len(zero_pairs) == 1
        pencils.append(pencil)
        pencil_records.append({'position': p, 'coefficients': [[str(v) for v in row] for row in pencil],
                               'saturation_steps': saturation, 'plucker_minors': minors,
                               'unique_zero_pair': zero_pairs[0],
                               'curve_type': 'two smooth conics meeting in two nodes'})
    graph_records = []
    for p, side in product(range(4), range(2)):
        matrix = quartics[p, side]
        comparison = geometry.quadratic_ideal_degree_four(pencils[(p+side) % 4])
        assert geometry.color_rank_and_nullspace(
            matrix.col_join(comparison), 4, (parameter,), False)[0] == 19
        records = []
        for color, (block, rows) in enumerate(polynomial_color_blocks(matrix, 4, loc)):
            record = loc.rank_cover(block, (7,4,4,4)[color], f'graph {p}/{side}/{color}')
            record['original_row_correspondence'] = rows
            records.append(record)
        graph_records.append({'position': p, 'side': side, 'color_ranks': records,
                              'generic_joined_rank': 19})
    report('all eight graph projections certified on the whole declared open')

    tensors = cyclic_tensors(tensor)
    contractions = [sp.Matrix([[tensors[p][word+(h,)] for h in range(4)] for word in TRIPLES])
                    for p in range(4)]
    contraction_membership = []
    for p in range(4):
        for side in (0, 1):
            target = source_matrices[(p+side) % 4]
            vectors = [sp.Matrix([[contractions[p][TRIPLES.index(
                (a,b,letter) if side == 0 else (letter,a,b)), h] for a,b in PAIRS]])
                for h, letter in product(range(4), repeat=2)]
            record = membership(target, vectors, loc.field)
            record.update({'position': p, 'side': side})
            contraction_membership.append(record)
    contraction_ranks, quartic_ranks, flattening_ranks = [], [], []
    for p in range(4):
        contraction_ranks.append(loc.rank_cover(contractions[p], 4, f'contractions {p}'))
        for color in range(4):
            words = [word for word in QUADRUPLES if word[0]^word[1]^word[2]^word[3] == color]
            left = sp.Matrix([[contractions[p][TRIPLES.index(word[:3]), h]
                               if word[3] == h^color else 0 for h in range(4)] for word in words])
            right = sp.Matrix([[contractions[(p+1) % 4][TRIPLES.index(word[1:]), h]
                                if word[0] == h^color else 0 for h in range(4)] for word in words])
            if color == 0:
                candidate = sp.Matrix([tensors[p][word] for word in words])
                assert left*sp.ones(4, 1) == candidate
                assert right*sp.ones(4, 1) == candidate
            quartic_ranks.append(loc.rank_cover(left.row_join(-right), 7 if color == 0 else 8,
                                                f'quartic intersection {p}/{color}'))
        for cut, rank in ((1,4), (2,6), (3,4)):
            matrix = sp.Matrix(4**cut, 4**(4-cut), [tensors[p][word] for word in QUADRUPLES])
            flattening_ranks.append(loc.rank_cover(matrix, rank, f'flattening {p}/{cut}'))
    report('finite Frobenius dual certified by raw contractions and actual minor covers')
    return {'field': 'QQ('+str(parameter)+')', 'parameter': str(parameter),
            'delta': str(sp.factor(loc.delta)), 'base_point': str(loc.base_point),
            'source_identification': source_records, 'source_rank_covers': source_ranks,
            'cubic_rank_covers': cubic_ranks, 'shift_relation_membership': relation_shift,
            'shift_normal_membership': normal_shift, 'normality_membership': normality,
            'quotient_rank_covers': quotient_ranks, 'pencils': pencil_records,
            'graph_projections': graph_records, 'contraction_membership': contraction_membership,
            'contraction_rank_covers': contraction_ranks,
            'quartic_intersection_covers': quartic_ranks,
            'flattening_rank_covers': flattening_ranks,
            'scope': 'All inputs of the two-normal recognition theorem hold on D(delta). '
                     'Nodal section-algebra Koszulity is supplied by the independently proved theorem. '
                     'Every fiber there is four-dimensional binomial AS regular.'}
