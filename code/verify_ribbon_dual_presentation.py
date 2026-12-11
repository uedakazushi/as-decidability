#!/usr/bin/env python3
"""Exact quadratic certificates for split genus-one ribbon section algebras.

Checks multiplication in explicit line-bundle charts, quadratic orthogonality,
all universal indexed dual overlaps, the moving Casimir commutator, and the
canonical six-relation lift.  Arbitrary six-plane AS recognition and geometric
ribbon classification are not conclusions of this finite computation.

as-decidability, 2026-12-11 / v0.32.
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


LETTERS = "XYZW"


def clean(polynomial):
    return {word: sp.expand(value) for word, value in polynomial.items()
            if sp.expand(value) != 0}


def add(*polynomials):
    result = defaultdict(lambda: sp.Integer(0))
    for polynomial in polynomials:
        for word, coefficient in polynomial.items():
            result[word] += coefficient
    return clean(result)


class RibbonNormalForms:
    def __init__(self, parameters, kind="dual", finite=False):
        self.parameters = tuple(parameters)
        self.kind = kind
        self.finite = finite

    def rules(self, start):
        d = self.parameters[start % len(self.parameters)]
        if self.kind == "primal":
            return {(1, 0): {(0, 1): 1, (0, 3): -d},
                    (2, 1): {(1, 2): 1, (2, 3): -d},
                    (2, 0): {(0, 2): 1, (1, 3): -2*d},
                    (3, 0): {(0, 3): 1},
                    (3, 1): {(1, 3): 1},
                    (3, 2): {(2, 3): 1}}
        answer = {(0, 0): {}, (2, 2): {},
                  (1, 0): {(0, 1): -1},
                  (2, 1): {(1, 2): -1},
                  (2, 0): {(0, 2): -1, (1, 1): -1},
                  (3, 0): {(0, 3): -1, (0, 1): -d},
                  (3, 1): {(1, 3): -1, (0, 2): -2*d, (1, 1): -d},
                  (3, 2): {(2, 3): -1, (1, 2): -d}}
        if self.finite:
            answer[(1, 1)] = {}
            answer[(3, 3)] = {}
        return answer

    def reducible(self, pair):
        return pair in self.rules(0)

    def step(self, word, position, start=0):
        return {word[:position]+target+word[position+2:]: coefficient
                for target, coefficient in
                self.rules(start+position)[word[position:position+2]].items()}

    @lru_cache(None)
    def word(self, word, start=0):
        for position in range(len(word)-1):
            if self.reducible(word[position:position+2]):
                return tuple(sorted(self.reduce(self.step(word, position, start), start).items()))
        return ((word, sp.Integer(1)),)

    def reduce(self, polynomial, start=0):
        answer = defaultdict(lambda: sp.Integer(0))
        for word, value in polynomial.items():
            for normal, scalar in self.word(word, start):
                answer[normal] += value*scalar
        return clean(answer)

    def overlaps(self, start=0):
        answer = {}
        for word in product(range(4), repeat=3):
            if self.reducible(word[:2]) and self.reducible(word[1:]):
                left = self.reduce(self.step(word, 0, start), start)
                right = self.reduce(self.step(word, 1, start), start)
                answer[word] = add(left, {w: -c for w, c in right.items()})
        return answer

    def basis(self, degree):
        return [word for word in combinations_with_replacement(range(4), degree)
                if all(not self.reducible(word[i:i+2]) for i in range(degree-1))]

    def relations(self, start=0):
        return [add({word: 1}, {target: -coefficient
                    for target, coefficient in self.rules(start)[word].items()})
                for word in sorted(self.rules(start))]


def matrix(relations):
    return sp.Matrix([[relation.get(word, 0) for word in product(range(4), repeat=2)]
                      for relation in relations])


def section_relations(d):
    model = RibbonNormalForms((d,), kind="primal")
    return model.relations()+[{(3, 3): 1}, {(0, 2): 1, (2, 0): 1, (1, 1): -2}]


def chart_multiplication():
    t, epsilon, lam, mu = sp.symbols("t epsilon lambda mu")
    left = [1, t+lam*epsilon/2, t*t+lam*t*epsilon, epsilon]
    right = [1, t+mu*epsilon/2, t*t+mu*t*epsilon, epsilon]
    columns = []
    for a in left:
        for b in right:
            product_ab = sp.Poly(sp.expand(a*b), epsilon)
            f = sp.expand(product_ab.nth(0))
            g = sp.expand(product_ab.nth(1))
            top = sp.Poly(f, t).nth(4)
            residual = sp.Poly(sp.expand(g-(lam+mu)*top*t**3), t)
            assert residual.degree() <= 2
            columns.append([sp.Poly(f, t).nth(j) for j in range(5)]
                           +[residual.nth(j) for j in range(3)])
    multiplication = sp.Matrix.hstack(*(sp.Matrix(column) for column in columns))
    chosen = [0, 1, 5, 6, 10, 3, 7, 11]
    determinant = sp.expand(multiplication[:, chosen].det())
    assert determinant == 1
    q = matrix(section_relations((mu-lam)/2))
    assert multiplication*q.T == sp.zeros(8, 8)
    return {"section_basis_minor_columns": chosen,
            "section_basis_minor_determinant": 1,
            "all_eight_relations_vanish_identically": True}


def compute_certificate():
    d0, d1, d2, d3 = sp.symbols("d0:4")
    d = sp.Symbol("d")
    dual = RibbonNormalForms((d0, d1, d2, d3))
    overlaps = dual.overlaps()
    assert len(overlaps) == 12 and all(not residual for residual in overlaps.values())
    q, dual_matrix = matrix(section_relations(d0)), matrix(dual.relations())
    assert q.rank() == dual_matrix.rank() == 8
    assert q*dual_matrix.T == sp.zeros(8, 8)
    dimensions = [len(dual.basis(n)) for n in range(6)]
    assert dimensions == [1, 4, 8, 12, 16, 20]
    h = {(1, 1): 1}
    omega = {(1, 1, 1): 1, (0, 1, 2): -2}
    commutator = dual.reduce({(3, 1, 1): 1, (1, 1, 3): -1})
    expected = {word: (d1-d0)*coefficient for word, coefficient in omega.items()}
    assert commutator == clean(expected)

    stationary = RibbonNormalForms((d,))
    for letter in range(4):
        for central_word in ((1, 1), (3, 3)):
            assert not stationary.reduce(add({(letter,)+central_word: 1},
                                             {central_word+(letter,): -1}))
    for letter in range(3):
        assert not stationary.reduce(add(
            {(letter,)+word: coefficient for word, coefficient in omega.items()},
            {word+(letter,): -coefficient for word, coefficient in omega.items()}))
    assert not stationary.reduce(add(
        {(3,)+word: coefficient for word, coefficient in omega.items()},
        {word+(3,): coefficient for word, coefficient in omega.items()},
        {(1, 1, 1, 1): d}))
    omega_square = add(*[{u+v: a*b} for u, a in omega.items() for v, b in omega.items()])
    assert not stationary.reduce(add(omega_square, {(1, 1, 1, 1, 1, 1): -1}))

    primal = RibbonNormalForms((d0, d1), kind="primal")
    defects = primal.overlaps()
    difference = d1-d0
    expected_defects = {
        (3, 2, 1): {(2, 3, 3): difference},
        (3, 2, 0): {(1, 3, 3): 2*difference},
        (3, 1, 0): {(0, 3, 3): difference},
        (2, 1, 0): {(0, 2, 3): 2*difference,
                    (1, 1, 3): -2*difference,
                    (1, 3, 3): -2*d0*difference}}
    assert defects == {word: clean(residual) for word, residual in expected_defects.items()}
    cubic_basis = primal.basis(3)
    assert len(cubic_basis) == 20
    defect_matrix = sp.Matrix([[defects[word].get(target, 0) for target in cubic_basis]
                              for word in sorted(defects)])
    chosen = [cubic_basis.index(word) for word in
              ((0, 2, 3), (0, 3, 3), (1, 3, 3), (2, 3, 3))]
    defect_determinant = sp.factor(defect_matrix[:, chosen].det())
    assert sp.expand(defect_determinant-4*difference**4) == 0

    finite = RibbonNormalForms((d,), finite=True)
    finite_overlaps = finite.overlaps()
    assert len(finite_overlaps) == 20
    assert all(not residual for residual in finite_overlaps.values())
    finite_dimensions = [len(finite.basis(n)) for n in range(6)]
    assert finite_dimensions == [1, 4, 6, 4, 1, 0]
    top = (0, 1, 2, 3)
    pairings = []
    for n in range(5):
        pairing = sp.Matrix([[dict(finite.word(u+v)).get(top, 0)
                              for v in finite.basis(4-n)] for u in finite.basis(n)])
        determinant = sp.expand(pairing.det())
        assert determinant in (1, -1)
        pairings.append({"left_degree": n, "determinant": int(determinant)})
    return {"version": "0.32", "coefficient_ring": "QQ[d0,d1,d2,d3,lambda,mu]",
            "chart_multiplication": chart_multiplication(),
            "quadratic_orthogonality": True, "quadratic_ranks": [8, 8],
            "dual_critical_words": ["".join(LETTERS[a] for a in word) for word in overlaps],
            "all_dual_overlaps_zero_for_independent_adjacent_parameters": True,
            "dual_dimensions_through_five": dimensions,
            "moving_h_commutator_verified": True,
            "stationary_central_h_and_W_squared": True,
            "stationary_omega_squared_equals_h_cubed": True,
            "canonical_lift_cubic_defect_minor": str(defect_determinant),
            "canonical_lift_cubic_dimensions_equal_vs_unequal_parameters": [20, 16],
            "finite_dual_critical_words": ["".join(LETTERS[a] for a in word)
                                           for word in finite_overlaps],
            "finite_dual_dimensions": finite_dimensions,
            "canonical_lift_top_pairings": pairings,
            "scope": "Universal finite identities; general ribbon geometry and arbitrary six-plane AS lifting require paper proofs."}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--certificate-json", type=Path)
    args = parser.parse_args()
    start = perf_counter()
    certificate = compute_certificate()
    canonical = json.dumps(certificate, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    digest = hashlib.sha256(canonical.encode()).hexdigest()
    if args.certificate_json:
        args.certificate_json.parent.mkdir(parents=True, exist_ok=True)
        args.certificate_json.write_text(json.dumps(certificate, ensure_ascii=False, indent=2)+"\n")
    print(json.dumps({"status": "PASS", "seconds": round(perf_counter()-start, 3),
                      "certificate_sha256": digest,
                      "dual_critical_overlaps": len(certificate["dual_critical_words"]),
                      "canonical_lift_cubic_dimensions": [20, 16],
                      "certificate_json": str(args.certificate_json) if args.certificate_json else None},
                     ensure_ascii=False))


if __name__ == "__main__":
    main()
