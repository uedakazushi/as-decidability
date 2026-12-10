#!/usr/bin/env python3
"""Specialization-safe finite normal-extension inputs on the Klein curve.

All row and column choices are made at a specified rational point of the
SAME-COMPLETION curve (t=2 by default).
Each full relation matrix, including omitted rows, is checked against its
quotient projection over QQ(t).  Input denominators and actual pivot
determinants are recorded, not just denominators of a final RREF.

Public API:
  FactorRecorder(t, base_point=2, selection_prime=None, ordering='natural')
  nonzero_minor(matrix, rank, recorder, reason)
  adapted_paths(relations, maximum, recorder, label, report)
  compute_open_inputs(report=..., *, base_point=2, selection_prime=None,
                      ordering='natural', injection_mode='minors')
      -> (t, JSON-serializable certificate)
  compute_finite_inputs(tensor, normal_families, recorder, report=...,
                        injection_mode='dimensions') -> certificate
      Shared exact finite computation for one or several parameters.

The default certificate retains the original t=2 schema.  At another base
point, rank witnesses use ``*_at_base_point`` and ``specialization_point``;
``product_at_two`` always means the actual evaluation at 2 and the
certificate additionally contains ``product_at_base_point``.
If ``selection_prime=p`` is supplied, pivot choices use GF(p) at the
reduction of the rational base point.  All actual minors, complete-row
identities and quotient projections are still computed over QQ(t).
``ordering='reverse'`` chooses pivots from the opposite end, allowing
another chart at the same point without changing any rank assertion.
``ordering='shuffle:N'`` uses a deterministic integer-seeded permutation
for each column count; the seed affects selection only, never verification.
With ``injection_mode='dimensions'``, no injection minor is required:
q_0 injections follow from the verified A/B dimensions, while q_1
injections are conditional on the independently certified C dimensions.

The helper has no AS input at c=123/196, no old-curve input and no cache
dependency.  It certifies finite normality and the 14641 Frobenius-dual
conditions, together with either direct low injections or the stated
geometric dimension criterion.  The elliptic geometry is certified
separately by verify_klein_elliptic_open.py.

as-decidability, 2026-12-11 / v0.21.
"""

from functools import cache, reduce
from itertools import product
from math import comb
from operator import xor
from random import Random

import sympy as sp

import verify_klein_center_obstruction as obstruction
import verify_klein_euler_derivations as euler
import verify_klein_normal_pencil as normal


class FactorRecorder:
    """Primitive irreducible integer factors avoiding the chosen rational point."""

    def __init__(self, parameter, base_point=2, selection_prime=None, ordering='natural'):
        self.parameter = parameter
        self.base_point = sp.Rational(base_point)
        if selection_prime is not None:
            assert sp.Integer(selection_prime) == selection_prime
            selection_prime = int(selection_prime)
            assert sp.isprime(selection_prime)
        self.selection_prime = selection_prime
        if ordering not in ('natural', 'reverse'):
            assert isinstance(ordering, str) and ordering.startswith('shuffle:')
            int(ordering.removeprefix('shuffle:'))
        self.ordering = ordering
        if selection_prime is not None:
            assert int(self.base_point.q) % selection_prime != 0
        self.field = sp.QQ.frac_field(parameter)
        self._factors = {}
        self._factor_cache = {}
        self._rational_cache = {}

    def rational_parts(self, expression):
        expression = sp.sympify(expression)
        if expression not in self._rational_cache:
            value = sp.cancel(expression)
            self._rational_cache[expression] = sp.fraction(value)
        return self._rational_cache[expression]

    def _record_polynomial(self, expression, reason):
        expression = sp.expand(expression)
        if expression not in self._factor_cache:
            polynomial = sp.Poly(expression, self.parameter, domain=sp.QQ)
            assert not polynomial.is_zero
            if self.selection_prime is not None:
                assert self.modular_value(polynomial.eval(self.base_point)) != 0, reason
            factors = []
            for factor, _ in sp.factor_list(polynomial)[1]:
                _, integral = factor.clear_denoms(convert=True)
                _, primitive = integral.primitive()
                if primitive.LC() < 0:
                    primitive = -primitive
                assert primitive.degree() > 0
                assert primitive.eval(self.base_point) != 0
                if self.selection_prime is not None:
                    assert self.modular_value(primitive.eval(self.base_point)) != 0, reason
                factors.append(primitive)
            self._factor_cache[expression] = factors
        keys = []
        for factor in self._factor_cache[expression]:
            key = tuple(int(value) for value in factor.all_coeffs())
            if key not in self._factors:
                self._factors[key] = {
                    'polynomial': factor, 'first_reason': reason, 'uses': 0}
            self._factors[key]['uses'] += 1
            keys.append(str(factor.as_expr()))
        return keys

    def add_nonzero(self, expression, reason):
        numerator, denominator = self.rational_parts(expression)
        assert numerator != 0
        assert sp.Poly(numerator, self.parameter, domain=sp.QQ).eval(self.base_point) != 0
        assert sp.Poly(denominator, self.parameter, domain=sp.QQ).eval(self.base_point) != 0
        return sorted(set(self._record_polynomial(numerator, reason+' numerator')
                          + self._record_polynomial(denominator, reason+' denominator')))

    def add_denominators(self, values, reason):
        if isinstance(values, sp.MatrixBase):
            values = list(values)
        elif isinstance(values, (sp.Expr, int)):
            values = [values]
        keys = set()
        for value in set(values):
            _, denominator = self.rational_parts(value)
            keys.update(self._record_polynomial(denominator, reason))
        return sorted(keys)

    def specialize(self, matrix):
        return matrix.applyfunc(lambda value: sp.cancel(value).subs(self.parameter, self.base_point))

    def modular_value(self, value):
        """Reduce a rational number, rejecting a denominator divisible by p."""
        assert self.selection_prime is not None
        value = sp.Rational(value)
        prime = self.selection_prime
        denominator = int(value.q) % prime
        assert denominator != 0
        return (int(value.p) % prime)*pow(denominator, -1, prime) % prime

    def selection_matrix(self, matrix):
        """DomainMatrix over QQ or GF(p) used solely to choose pivot indices."""
        specialized = self.specialize(matrix)
        if self.selection_prime is None:
            return specialized.to_DM()
        residues = specialized.applyfunc(self.modular_value)
        return residues.to_DM().convert_to(sp.GF(self.selection_prime))

    def pivot_indices(self, matrix):
        """Independent columns, in the configured order and selection field."""
        specialized = self.selection_matrix(matrix)
        columns = list(range(matrix.cols))
        if self.ordering == 'reverse':
            columns.reverse()
        elif self.ordering.startswith('shuffle:'):
            seed = int(self.ordering.removeprefix('shuffle:'))
            Random(seed+1009*matrix.cols).shuffle(columns)
        ordered = specialized.extract(list(range(matrix.rows)), columns)
        return [columns[j] for j in ordered.rref()[1]]

    def evaluation_witness(self, expression, label):
        """Name a certified evaluation without changing the default t=2 schema."""
        value = sp.cancel(expression).subs(self.parameter, self.base_point)
        witness = ({label+'_at_two': str(value)} if self.base_point == 2 else
                   {label+'_at_base_point': str(value),
                    'specialization_point': str(self.base_point)})
        if self.selection_prime is not None:
            residue = self.modular_value(value)
            assert residue != 0
            witness.update({'selection_prime': self.selection_prime,
                            label+'_mod_selection_prime': residue})
        return witness

    def certificate(self):
        entries = sorted(self._factors.values(),
                         key=lambda row: (row['polynomial'].degree(),
                                          tuple(row['polynomial'].all_coeffs())))
        polynomial = sp.Poly(1, self.parameter, domain=sp.ZZ)
        records = []
        for entry in entries:
            factor = entry['polynomial']
            polynomial *= factor
            records.append({
                'factor': str(factor.as_expr()), 'degree': factor.degree(),
                'coefficients_ascending': [int(factor.nth(i))
                                           for i in range(factor.degree()+1)],
                'first_reason': entry['first_reason'], 'uses': entry['uses']})
        assert polynomial.eval(self.base_point) != 0
        certificate = {
            'parameter': str(self.parameter), 'base_point': str(self.base_point),
            'excluded_factors': [record['factor'] for record in records],
            'factor_records': records,
            'product_degree': polynomial.degree(),
            'product_coefficients_ascending': [int(polynomial.nth(i))
                                               for i in range(polynomial.degree()+1)],
            'product_at_two': str(polynomial.eval(2))}
        if self.base_point != 2:
            certificate['product_at_base_point'] = str(polynomial.eval(self.base_point))
        if self.ordering != 'natural':
            certificate['pivot_ordering'] = self.ordering
        if self.selection_prime is not None:
            residue = self.modular_value(polynomial.eval(self.base_point))
            assert residue != 0
            certificate.update({
                'selection_prime': self.selection_prime,
                'selection_residue': self.modular_value(self.base_point),
                'selection_field': f'GF({self.selection_prime})',
                'product_mod_selection_prime': residue,
                'selection_scope': 'Only pivot indices are selected in the finite field. '
                                   'All recorded determinants and full relation identities '
                                   'are verified over QQ(t). The product has nonzero '
                                   'reduction at the selected residue; thus no primitive '
                                   'irreducible f with a root at that residue divides it.'})
        return certificate


def domain_matrix(matrix, recorder):
    return matrix.to_DM().convert_to(recorder.field)


def matrix_product(left, right, recorder):
    return (domain_matrix(left, recorder)*domain_matrix(right, recorder)).to_Matrix()


def nonzero_minor(matrix, rank, recorder, reason):
    """Choose and certify a rank-size minor at the base point (a lower bound)."""
    denominator_factors = recorder.add_denominators(matrix, reason+' input denominators')
    columns = recorder.pivot_indices(matrix)[:rank]
    assert len(columns) == rank
    rows = recorder.pivot_indices(matrix[:, columns].T)[:rank]
    assert len(rows) == rank
    minor = matrix[rows, columns]
    determinant = (recorder.field.to_sympy(domain_matrix(minor, recorder).det())
                   if rank else sp.Integer(1))
    factors = recorder.add_nonzero(determinant, reason+' selected determinant')
    return {
        'shape': list(matrix.shape), 'minor_size': rank,
        'rows': rows, 'columns': columns,
        'input_denominator_factors': denominator_factors,
        'determinant_factors': factors,
        **recorder.evaluation_witness(determinant, 'determinant'),
        'matrix_sha256': euler.matrix_digest(matrix)}


def quotient_projection(matrix, recorder, reason):
    """A basis of a full row quotient, with all omitted relations checked."""
    recorder.add_denominators(matrix, reason+' all relation-row denominators')
    pivot_columns = recorder.pivot_indices(matrix)
    rank = len(pivot_columns)
    free_columns = [j for j in range(matrix.cols) if j not in pivot_columns]
    if rank:
        rows = recorder.pivot_indices(matrix[:, pivot_columns].T)
        assert len(rows) == rank
        minor = matrix[rows, pivot_columns]
        minor_dm = domain_matrix(minor, recorder)
        determinant = recorder.field.to_sympy(minor_dm.det())
        determinant_factors = recorder.add_nonzero(determinant, reason+' actual rank minor')
        coefficients = (minor_dm.inv()
                        * domain_matrix(matrix[rows, free_columns], recorder)).to_Matrix()
    else:
        rows, determinant_factors = [], []
        determinant = sp.Integer(1)
        coefficients = sp.zeros(0, len(free_columns))
    projection = sp.zeros(len(free_columns), matrix.cols)
    for j, column in enumerate(free_columns):
        projection[j, column] = 1
    for j, column in enumerate(pivot_columns):
        projection[:, column] = -coefficients[j, :].T
    recorder.add_denominators(projection, reason+' projection denominators')
    assert (domain_matrix(projection, recorder)
            * domain_matrix(matrix.T, recorder)).is_zero_matrix
    return projection, free_columns, {
        'label': reason, 'relation_shape': list(matrix.shape), 'rank': rank,
        'quotient_dimension': len(free_columns), 'minor_rows': rows,
        'minor_columns': pivot_columns, 'free_columns': free_columns,
        'minor_factors': determinant_factors,
        **recorder.evaluation_witness(determinant, 'minor'),
        'all_relation_rows_annihilated': True,
        'relation_matrix_sha256': euler.matrix_digest(matrix),
        'projection_sha256': euler.matrix_digest(projection)}


def relation_frame(matrix, recorder, label):
    """Specialization-safe column basis for an original 16x16 flattening."""
    witness = nonzero_minor(matrix, 6, recorder, label)
    rows, columns = witness['rows'], witness['columns']
    frame = matrix[:, columns]
    inverse = domain_matrix(frame[rows, :], recorder).inv()
    coefficients = (inverse*domain_matrix(matrix[rows, :], recorder)).to_Matrix()
    recorder.add_denominators(coefficients, label+' full-column expansion denominators')
    assert matrix_product(frame, coefficients, recorder) == matrix.applyfunc(sp.cancel)
    relations = []
    for column in range(frame.cols):
        row = list(frame[:, column])
        colors = {a ^ b for (a, b), value in
                  zip(product(range(4), repeat=2), row) if value}
        assert len(colors) == 1
        relations.append((next(iter(colors)), row))
    witness['every_original_column_in_frame_verified'] = True
    witness['full_column_expansion_sha256'] = euler.matrix_digest(coefficients)
    return relations, witness


def adapted_paths(relations, maximum, recorder, label, report=lambda _: None):
    """All path quotients at the chosen point; no unrecorded rank choice."""
    basis = {(p, 0, h): [()] if h == 0 else []
             for p, h in product(range(4), repeat=2)}
    prepend, witnesses = {}, []

    @cache
    def image(position, word):
        if not word:
            return sp.ones(1, 1)
        color = reduce(xor, word, 0)
        return matrix_product(prepend[position, len(word), color, word[0]],
                              image((position+1) % 4, word[1:]), recorder)

    for degree in range(1, maximum+1):
        for position, color in product(range(4), repeat=2):
            words = [(a,)+word for a in range(4)
                     for word in basis[(position+1) % 4, degree-1, color ^ a]]
            offsets = [sum(word[0] < a for word in words) for a in range(5)]
            rows = []
            if degree >= 2:
                for relation_color, relation in relations[position]:
                    for tail in basis[(position+2) % 4, degree-2, color ^ relation_color]:
                        vector = sp.zeros(1, len(words))
                        for address, coefficient in enumerate(relation):
                            if coefficient:
                                a, b = divmod(address, 4)
                                vector[:, offsets[a]:offsets[a+1]] += (
                                    coefficient*image((position+1) % 4, (b,)+tail).T)
                        rows.append(vector.applyfunc(sp.cancel))
            matrix = sp.Matrix.vstack(*rows) if rows else sp.zeros(0, len(words))
            projection, free, witness = quotient_projection(
                matrix, recorder, f'{label}: degree {degree}, position {position}, color {color}')
            basis[position, degree, color] = [words[j] for j in free]
            for a in range(4):
                prepend[position, degree, color, a] = projection[:, offsets[a]:offsets[a+1]]
            witnesses.append(witness)
        report(f'{label}: specialization-safe paths through degree {degree}')
    return basis, image, witnesses


def finite_injections(basis, image, selected, recorder, label):
    reduce_form = normal.reducer(basis, image)
    witnesses = []
    for degree, position, color, side in product(range(3), range(4), range(4), range(2)):
        source_position = (position+2) % 4 if side == 0 else position
        source = basis[source_position, degree, color]
        if not source:
            continue
        columns = []
        for word in source:
            form = (normal.word_product(selected[position], {word: sp.Integer(1)})
                    if side == 0 else
                    normal.word_product({word: sp.Integer(1)},
                                        selected[(position+degree) % 4]))
            columns.append(reduce_form(position, form))
        matrix = sp.Matrix.hstack(*columns)
        witness = nonzero_minor(
            matrix, len(source), recorder,
            f'{label}: degree {degree}, position {position}, color {color}, side {side}')
        witness.update({'source_degree': degree, 'position': position,
                        'color': color, 'side': 'left' if side == 0 else 'right',
                        'source_dimension': len(source), 'label': label})
        witnesses.append(witness)
    return witnesses


def compute_open_inputs(report=lambda _: None, *, base_point=2, selection_prime=None,
                        ordering='natural', injection_mode='minors'):
    """Certify the finite inputs on a chart containing a rational base point.

    A point where any required input is undefined or has the wrong rank is
    rejected.  No generic AS regularity or AS property of the point is used.
    """
    assert injection_mode in ('minors', 'dimensions')
    parameter, tensor = obstruction.same_completion_curve()
    recorder = FactorRecorder(parameter, base_point=base_point,
                              selection_prime=selection_prime, ordering=ordering)
    certificate = compute_finite_inputs(
        tensor, normal.normal_families(parameter), recorder, report,
        injection_mode=injection_mode)
    return parameter, certificate


def compute_finite_inputs(tensor, normal_families, recorder, report=lambda _: None,
                          *, injection_mode='dimensions'):
    """Shared finite calculation for a specified same-completion tensor.

    The recorder supplies the coefficient field and specialization-safe
    rank witnesses; it may have one or several independent parameters.
    Normal families are actual word coefficient dictionaries, never an AS
    hypothesis. The prescribed shift involution is verified below.
    """
    assert injection_mode in ('minors', 'dimensions')
    for index, family in enumerate(normal_families):
        recorder.add_denominators(
            [value for component in family for value in component.values()],
            f'normal family {index} input denominators')
    gram = sp.Matrix(16, 16, list(tensor))
    flip = [4*b+a for a, b in product(range(4), repeat=2)]
    input_matrices = [gram, gram[flip, :], gram.T, gram.T[flip, :]]
    ambient, relation_charts = [], []
    for p, matrix in enumerate(input_matrices):
        component, witness = relation_frame(matrix, recorder, f'original relation position {p}')
        ambient.append(component)
        relation_charts.append(witness)
    intermediate = normal.add_quadratic_family(ambient, normal_families[0])
    ab, ai, a_charts = adapted_paths(ambient, 4, recorder, 'A', report)
    bb, bi, b_charts = adapted_paths(intermediate, 4, recorder, 'B=A/(q0)', report)
    for name, basis, expected in [('A', ab, [1, 4, 10, 20, 35]),
                                  ('B', bb, [1, 4, 9, 16, 25])]:
        assert [[sum(len(basis[p, degree, color]) for color in range(4))
                 for degree in range(5)] for p in range(4)] == [expected]*4

    # Check the normalizing involution in the certified quotient, rather than
    # treating a generic rank equality as a specialization certificate.
    reduce_form = normal.reducer(ab, ai)
    for p in range(4):
        for _, row in ambient[p]:
            shifted = {(a ^ (p % 2), b ^ ((p+1) % 2)): coefficient
                       for (a, b), coefficient in
                       zip(product(range(4), repeat=2), row) if coefficient}
            assert reduce_form((p+2) % 4, shifted).is_zero_matrix
    for selected in normal_families:
        for p in range(4):
            shifted = {(a ^ (p % 2), b ^ ((p+1) % 2)): coefficient
                       for (a, b), coefficient in selected[p].items()}
            assert (reduce_form((p+2) % 4, shifted)
                    == reduce_form((p+2) % 4, selected[(p+2) % 4]))
            for a in range(4):
                assert (reduce_form(p, normal.word_product(
                    {(a,): sp.Integer(1)}, selected[(p+1) % 4]))
                    == reduce_form(p, normal.word_product(
                        selected[p], {(a ^ (p % 2),): sp.Integer(1)})))
    for p in range(4):
        assert (reduce_form(p, normal.word_product(normal_families[0][p],
                                                  normal_families[1][(p+2) % 4]))
                == reduce_form(p, normal.word_product(normal_families[1][p],
                                                      normal_families[0][(p+2) % 4])))
    report('normality, common involution and commutation verified over the recorded chart')
    if injection_mode == 'minors':
        injections = finite_injections(ab, ai, normal_families[0], recorder, 'A, q0')
        injections += finite_injections(bb, bi, normal_families[1], recorder, 'B, q1')
        report('all source-degree 0/1/2 injection minors recorded')
    else:
        injections = []
        a_profile = [1, 4, 10, 20, 35]
        b_profile = [1, 4, 9, 16, 25]
        c_profile = [1, 4, 8, 12, 16]
        dimension_differences = []
        for degree in range(3):
            assert a_profile[degree+2]-b_profile[degree+2] == a_profile[degree]
            assert b_profile[degree+2]-c_profile[degree+2] == b_profile[degree]
            dimension_differences.append({
                'source_degree': degree,
                'A_target_dimension': a_profile[degree+2],
                'B_target_dimension': b_profile[degree+2],
                'required_C_target_dimension': c_profile[degree+2],
                'A_source_dimension': a_profile[degree],
                'B_source_dimension': b_profile[degree],
                'q0_kernel_dimension': 0,
                'q1_kernel_dimension_if_C_profile_holds': 0})
        report('low injections from dimension differences: q0 verified; q1 conditional on geometric C profile')

    dual, dual_relation_charts = [], []
    for p in range(4):
        matrix = sp.Matrix([row for _, row in ambient[p]])
        kernel_rows, _, witness = quotient_projection(matrix, recorder, f'dual annihilator {p}')
        assert kernel_rows.rows == 10
        component = []
        for row in kernel_rows.tolist():
            colors = {a ^ b for (a, b), value in
                      zip(product(range(4), repeat=2), row) if value}
            assert len(colors) == 1
            component.append((next(iter(colors)), row))
        dual.append(component)
        dual_relation_charts.append(witness)
    eb, ei, e_charts = adapted_paths(dual, 5, recorder, 'E=A!', report)
    dual_dimensions = [[sum(len(eb[p, degree, color]) for color in range(4))
                        for degree in range(6)] for p in range(4)]
    assert dual_dimensions == [[1, 4, 6, 4, 1, 0]]*4
    pairings = []
    for p, degree in product(range(4), range(5)):
        left = [word for color in range(4) for word in eb[p, degree, color]]
        right = [word for color in range(4)
                 for word in eb[(p+degree) % 4, 4-degree, color]]
        rows = []
        for u in left:
            values = []
            for v in right:
                image = ei(p, u+v)
                assert image.rows in (0, 1)
                values.append(image[0] if image.rows else sp.Integer(0))
            rows.append(values)
        matrix = sp.Matrix(rows)
        assert matrix.shape == (comb(4, degree),)*2
        witness = nonzero_minor(matrix, comb(4, degree), recorder,
                                f'Frobenius position {p}, degree {degree}')
        witness.update({'position': p, 'degree': degree})
        pairings.append(witness)
    report('finite 146410 dual and all Frobenius determinants recorded')
    certificate = recorder.certificate()
    certificate.update({
        'mode': 'specialization-safe normal-extension finite open inputs',
        'field': 'QQ(t)', 'curve': 'same completion S_prime=S',
        'relation_frames': [[{'color': color, 'coefficients': [str(value) for value in row]}
                             for color, row in component] for component in ambient],
        'original_relation_identification_charts': relation_charts,
        'path_charts_A': a_charts, 'path_charts_B': b_charts,
        'dual_annihilator_charts': dual_relation_charts,
        'path_charts_E': e_charts,
        'normality_involution_commutation_verified': True,
        'low_injection_minors': injections,
        'dual_dimensions_through_five': dual_dimensions,
        'frobenius_determinant_witnesses': pairings,
        'conditions_on_recorded_open': [
            'Original W and W^T column spaces specialize to the recorded rank-six relations.',
            'All A and B path quotient bases through degree four are valid, including all omitted relation rows.',
            'The quadratic dual is the fiberwise annihilator and has dimensions 146410 and perfect pairings.',
            ('q0,q1 commute and normalize through the same involution; all required left/right low injections hold.'
             if injection_mode == 'minors' else
             'q0,q1 commute and normalize through the same involution; q0 low injections follow from A/B dimensions. '
             'The q1 low injections require the independent geometric C dimensions.')
        ],
        'scope': 'These finite conditions hold on the explicitly recorded principal '
                 f'open and the exclusion polynomial is nonzero at t={recorder.base_point}. Geometric '
                 'Koszulity of the two-normal quotient is an independent certificate '
                 'to be combined with this helper; generic AS regularity or the '
                 'AS fiber c are never used.'})
    if injection_mode == 'dimensions':
        certificate.update({
            'injection_mode': 'dimensions',
            'conditional_low_injection_witnesses': {
                'verified_A_profile_at_all_four_starts': a_profile,
                'verified_B_profile_at_all_four_starts': b_profile,
                'required_C_profile_at_all_four_starts': c_profile,
                'dimension_differences': dimension_differences,
                'applies_to': 'Both left and right multiplication at each of the four starts.',
                'normal_ideal_argument': 'Normality identifies each image with the degree-n+2 part '
                                        'of the corresponding principal ideal. The target-minus-quotient '
                                        'dimension equals the source dimension for n=0,1,2. All four '
                                        'row profiles agree, so both starting-index shifts have these dimensions.',
                'independent_input_required': 'The elliptic quotient certificate must establish C dimensions '
                                              '1,4,8,12,16 at all four starts. No C dimension is assumed '
                                              'to have been independently verified by this helper.'},
            'scope': 'The recorded open certifies A/B dimensions, normality, the q0 low injections, '
                     'and the 146410 Frobenius dual. The q1 low injections additionally require the '
                     'displayed C dimensions from an independent geometric certificate. No injection '
                     'minor is used or excluded in this mode; the dimension differences then prove '
                     'all left/right low injections. Generic AS regularity and the AS fiber c are never used.'})
    if hasattr(recorder, 'parameters'):
        certificate['field'] = 'QQ('+','.join(map(str, recorder.parameters))+')'
        certificate['curve'] = 'multiparameter same completion S_prime=S'
    return certificate
