#!/usr/bin/env python3
"""Exact certificates for the fourfold-line dual Frobenius rank theorem.

Universal checks use independent adjacent parameters in S(delta)!, then
the mixed degree-two pairing and its determinant.  Constant-parameter
Frobenius models verify every top pairing and the annihilator-quotient
ranks.  The all-index ideal, socle and quadratic point-module arguments
are mathematical proofs in fourfold-dual-frobenius.tex.

as-decidability, 2026-12-11 / v0.29.
"""

import argparse
from collections import defaultdict
from functools import lru_cache
import hashlib
from itertools import combinations_with_replacement, product
import json
from pathlib import Path
from time import perf_counter

import sympy as sp


LETTERS = 'WZXY'


def clean(polynomial):
    return {word: sp.expand(value) for word, value in polynomial.items()
            if sp.expand(value) != 0}


class DualNormalForms:
    """W<Z<X<Y; W,Z square zero; optional additional cuts X^2,Y^2."""
    def __init__(self, parameters, square_cuts=False):
        self.parameters = tuple(parameters)
        self.square_cuts = square_cuts

    def reducible(self, a, b):
        return a > b or (a == b and (a < 2 or self.square_cuts))

    def step(self, word, position, start):
        a, b = word[position:position+2]
        assert self.reducible(a, b)
        if a == b:
            return {}
        result = {word[:position]+(b, a)+word[position+2:]: -1}
        if (a, b) == (3, 2):
            coefficient = self.parameters[(start+position) % len(self.parameters)]
            result[word[:position]+(0, 1)+word[position+2:]] = -coefficient
        return result

    def reduce(self, polynomial, start=0):
        answer = defaultdict(lambda: sp.Integer(0))
        for word, value in polynomial.items():
            for normal, scalar in self.word(word, start):
                answer[normal] += value*scalar
        return clean(answer)

    @lru_cache(None)
    def word(self, word, start=0):
        for position in range(len(word)-1):
            if self.reducible(*word[position:position+2]):
                return tuple(sorted(self.reduce(self.step(word, position, start), start).items()))
        return ((word, sp.Integer(1)),)

    def overlaps(self, start=0):
        checked = []
        for word in product(range(4), repeat=3):
            if self.reducible(*word[:2]) and self.reducible(*word[1:]):
                assert self.reduce(self.step(word, 0, start), start) == self.reduce(self.step(word, 1, start), start)
                checked.append(''.join(LETTERS[j] for j in word))
        return checked

    def basis(self, degree):
        return [word for word in combinations_with_replacement(range(4), degree)
                if all(not self.reducible(*word[j:j+2]) for j in range(degree-1))]

    def relations(self, start=0):
        relations = []
        for word in product(range(4), repeat=2):
            if self.reducible(*word):
                relation = defaultdict(lambda: sp.Integer(0), {word: 1})
                for target, coefficient in self.step(word, 0, start).items():
                    relation[target] -= coefficient
                relations.append(clean(relation))
        return relations


def relation_matrix(relations):
    return sp.Matrix([[relation.get(word, 0) for word in product(range(4), repeat=2)]
                      for relation in relations])


def primal_relations(parameter):
    # Order w,z,x,y; the last two relations are the square cuts.
    relations = [{(a, b): 1, (b, a): -1}
                 for a, b in ((3, 2), (2, 0), (3, 0), (2, 1), (3, 1))]
    relations.append({(1, 0): 1, (0, 1): -1, (2, 3): parameter})
    relations.extend([{(2, 2): 1}, {(3, 3): 1}])
    return relation_matrix(relations)


def eta_multiplication(model, degree, right=False):
    source, target = model.basis(degree), model.basis(degree+2)
    rows = {word: i for i, word in enumerate(target)}
    matrix = sp.zeros(len(target), len(source))
    for column, word in enumerate(source):
        multiplied = word+(0, 1) if right else (0, 1)+word
        for normal, coefficient in model.word(multiplied):
            matrix[rows[normal], column] = coefficient
    return matrix


def compute_certificate():
    parameter_window = sp.symbols('d0:4')
    d0 = parameter_window[0]
    # All products checked here have length at most four, so no parameter wraps.
    dual = DualNormalForms(parameter_window)
    overlaps = dual.overlaps()
    assert len(overlaps) == 12
    dimensions = [len(dual.basis(n)) for n in range(6)]
    assert dimensions == [1, 4, 8, 12, 16, 20]
    qm, dm = primal_relations(d0), relation_matrix(dual.relations())
    assert qm.rank() == dm.rank() == 8
    assert qm*dm.T == sp.zeros(8, 8)
    for letter in range(4):
        assert dual.word((0, 1, letter)) == dual.word((letter, 0, 1))
    assert not dual.word((0, 1, 0)) and not dual.word((0, 1, 1))

    a, b, c = sp.symbols('a b c')
    top_values = {(0, 1, 2, 2): a, (0, 1, 2, 3): b, (0, 1, 3, 3): c}
    mixed = [(0, 2), (0, 3), (1, 2), (1, 3)]
    pairing = sp.Matrix([[sum(value*top_values.get(word, 0) for word, value in dual.word(u+v))
                          for v in mixed] for u in mixed])
    tau = sp.Matrix([[a, b], [-b, c]])
    expected = sp.BlockMatrix([[sp.zeros(2), -tau], [tau, sp.zeros(2)]]).as_explicit()
    assert pairing == expected
    assert sp.expand(pairing.det()-tau.det()**2) == 0
    assert all(not dual.word((0, 1)+word) for word in mixed)
    admissible = [(k, ell) for k in range(3) for ell in range(3) if 3+k+3+ell <= 6]
    assert admissible == [(0, 0)]

    d = sp.Symbol('d')
    model = DualNormalForms((d,), square_cuts=True)
    finite_overlaps = model.overlaps()
    assert len(finite_overlaps) == 20
    finite_dimensions = [len(model.basis(n)) for n in range(6)]
    assert finite_dimensions == [1, 4, 6, 4, 1, 0]
    em = relation_matrix(model.relations())
    assert em.rank() == 10 and primal_relations(d)[:6, :]*em.T == sp.zeros(6, 10)
    top = tuple(range(4))
    frobenius = []
    eta_ranks = []
    for degree in range(5):
        left, right = model.basis(degree), model.basis(4-degree)
        matrix = sp.Matrix([[dict(model.word(u+v)).get(top, 0) for v in right] for u in left])
        determinant = sp.expand(matrix.det())
        assert determinant in (1, -1)
        frobenius.append({'left_degree': degree, 'dimension': len(left),
                          'determinant_over_QQ_d': int(determinant)})
        lm, rm = eta_multiplication(model, degree), eta_multiplication(model, degree, right=True)
        assert lm == rm
        eta_ranks.append(lm.rank())
    assert eta_ranks == [1, 2, 1, 0, 0]
    return {'version': '0.29', 'universal_coefficient_ring': 'QQ[d0,d1,d2,d3,a,b,c]',
            'quadratic_annihilator_ranks': [8, 8], 'orthogonality_checked': True,
            'full_dual_critical_words': overlaps, 'full_dual_dimensions_through_five': dimensions,
            'eta_width_one_normality': True, 'eta_annihilates_W_and_Z': True,
            'mixed_basis': ['WX', 'WY', 'ZX', 'ZY'],
            'mixed_pairing': [[str(value) for value in row] for row in pairing.tolist()],
            'mixed_pairing_determinant': str(sp.factor(pairing.det())),
            'nilpotent_branch_admissible_rank_pairs': admissible,
            'constant_frobenius_model': {'coefficient_ring': 'QQ[d]',
                                         'critical_words': finite_overlaps,
                                         'dimensions_through_five': finite_dimensions,
                                         'top_pairings': frobenius,
                                         'eta_left_and_right_ranks': eta_ranks},
            'scope': 'Universal finite identities and exact model pairings. The proof for arbitrary indexed finite Frobenius quotients, including the two-sided annihilator ideal and exclusion of its one-dimensional-arrow quotient, is in the paper; it is not inferred from these computations.'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--certificate-json', type=Path)
    args = parser.parse_args()
    started = perf_counter()
    certificate = compute_certificate()
    canonical = json.dumps(certificate, sort_keys=True, separators=(',', ':'), default=int)
    if args.certificate_json:
        args.certificate_json.parent.mkdir(parents=True, exist_ok=True)
        args.certificate_json.write_text(json.dumps(certificate, indent=2, sort_keys=True, default=int)+'\n')
    print(json.dumps({'status': 'PASS', 'seconds': round(perf_counter()-started, 3),
                      'certificate_sha256': hashlib.sha256(canonical.encode()).hexdigest()}))


if __name__ == '__main__':
    main()
