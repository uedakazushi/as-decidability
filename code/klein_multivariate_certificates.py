#!/usr/bin/env python3
"""Exact specialization-safe rank charts over a rational function field.

Extends the univariate recorder without changing its certificate schema.
All variables are independent. A list of factors describes one principal
open; no gcd shortcut is used to infer a union of multivariate opens.

as-decidability, 2026-12-11 / v0.21.
"""

import sympy as sp

from klein_normal_open_inputs import FactorRecorder


class MultivariateFactorRecorder(FactorRecorder):
    """Record actual polynomial factors and their nonzero rational witness."""

    def __init__(self, parameters, base_point, selection_prime=None, ordering='natural'):
        self.parameters = tuple(parameters)
        self.parameter = self.parameters
        self.base_point = tuple(map(sp.Rational, base_point))
        assert len(self.parameters) == len(self.base_point) >= 2
        assert len(set(self.parameters)) == len(self.parameters)
        self.specialization = dict(zip(self.parameters, self.base_point))
        if selection_prime is not None:
            assert sp.Integer(selection_prime) == selection_prime
            selection_prime = int(selection_prime)
            assert sp.isprime(selection_prime)
            assert all(int(value.q) % selection_prime for value in self.base_point)
        self.selection_prime = selection_prime
        if ordering not in ('natural', 'reverse'):
            assert isinstance(ordering, str) and ordering.startswith('shuffle:')
            int(ordering.removeprefix('shuffle:'))
        self.ordering = ordering
        self.field = sp.QQ.frac_field(*self.parameters)
        self._factors = {}
        self._factor_cache = {}
        self._rational_cache = {}

    def at_base(self, expression):
        return sp.cancel(expression).xreplace(self.specialization)

    def _record_polynomial(self, expression, reason):
        expression = sp.expand(expression)
        if expression not in self._factor_cache:
            polynomial = sp.Poly(expression, *self.parameters, domain=sp.QQ)
            assert not polynomial.is_zero
            value = self.at_base(polynomial.as_expr())
            assert value != 0, reason
            if self.selection_prime is not None:
                assert self.modular_value(value) != 0, reason
            factors = []
            for factor, _ in sp.factor_list(polynomial)[1]:
                _, integral = factor.clear_denoms(convert=True)
                _, primitive = integral.primitive()
                if primitive.LC() < 0:
                    primitive = -primitive
                assert primitive.total_degree() > 0
                value = self.at_base(primitive.as_expr())
                assert value != 0, reason
                if self.selection_prime is not None:
                    assert self.modular_value(value) != 0, reason
                factors.append(primitive)
            self._factor_cache[expression] = factors
        keys = []
        for factor in self._factor_cache[expression]:
            key = tuple((powers, int(value)) for powers, value in factor.terms())
            if key not in self._factors:
                self._factors[key] = {
                    'polynomial': factor, 'first_reason': reason, 'uses': 0}
            self._factors[key]['uses'] += 1
            keys.append(str(factor.as_expr()))
        return keys

    def add_nonzero(self, expression, reason):
        numerator, denominator = self.rational_parts(expression)
        assert self.at_base(numerator) != 0, reason
        assert self.at_base(denominator) != 0, reason
        return sorted(set(self._record_polynomial(numerator, reason+' numerator')
                          + self._record_polynomial(denominator, reason+' denominator')))

    def specialize(self, matrix):
        return matrix.applyfunc(self.at_base)

    def evaluation_witness(self, expression, label):
        value = self.at_base(expression)
        witness = {label+'_at_base_point': str(value),
                   'specialization_point': [str(v) for v in self.base_point]}
        if self.selection_prime is not None:
            residue = self.modular_value(value)
            assert residue != 0
            witness.update({'selection_prime': self.selection_prime,
                            label+'_mod_selection_prime': residue})
        return witness

    def certificate(self):
        def key(row):
            polynomial = row['polynomial']
            return (polynomial.total_degree(),
                    tuple((powers, int(value)) for powers, value in polynomial.terms()))
        entries = sorted(self._factors.values(), key=key)
        polynomial = sp.Poly(1, *self.parameters, domain=sp.ZZ)
        records = []
        for entry in entries:
            factor = entry['polynomial']
            polynomial *= factor
            records.append({
                'factor': str(factor.as_expr()),
                'total_degree': int(factor.total_degree()),
                'degrees_by_parameter': list(map(int, factor.degree_list())),
                'terms': [[list(powers), int(value)] for powers, value in factor.terms()],
                'first_reason': entry['first_reason'], 'uses': entry['uses']})
        value = self.at_base(polynomial.as_expr())
        assert value != 0
        certificate = {
            'parameters': list(map(str, self.parameters)),
            'base_point': list(map(str, self.base_point)),
            'excluded_factors': [row['factor'] for row in records],
            'factor_records': records,
            'product_total_degree': int(polynomial.total_degree()),
            'product_degrees_by_parameter': list(map(int, polynomial.degree_list())),
            'product_at_base_point': str(value),
            'interpretation': 'One sufficient principal open, the nonvanishing of every '
                              'recorded factor. No multivariate gcd coverage assertion.'}
        if self.ordering != 'natural':
            certificate['pivot_ordering'] = self.ordering
        if self.selection_prime is not None:
            residue = self.modular_value(value)
            assert residue != 0
            certificate.update({'selection_prime': self.selection_prime,
                                'product_mod_selection_prime': residue,
                                'selection_scope': 'Only pivot indices use the finite field; '
                                    'all determinants and full relation identities use '
                                    'the rational function field in independent parameters.'})
        return certificate
