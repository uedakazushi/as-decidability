#!/usr/bin/env python3
"""Exact finite word checks for the fourfold Frobenius-to-PBW criterion.

The general theorem is proved in fourfold-frobenius-pbw.tex, using the
separate Frobenius binary-rank theorem and the Diamond Lemma. This script
checks its universal degree-three rewriting calculation, not all degrees
of an arbitrary input algebra.

The binary relation is vu=q*uv+h*u^2. The five remaining inversion rules
have arbitrary binary quadratic corrections at each of the two positions
needed in degree three. Quantum (including q=0) and Jordan cases are
specializations. No sampled rank is used in the universal calculation.

as-decidability, 2026-12-11 / v0.29.
"""

import argparse
from collections import defaultdict
from functools import cache
import hashlib
from itertools import combinations_with_replacement, product
import json
from math import comb
from pathlib import Path
from time import perf_counter

import sympy as sp

from verify_fourfold_binary_rigidity import add, clean, scale


LETTERS = "uvwz"
BINARY_WORDS = ((0, 0), (0, 1), (1, 1))
LEADING_PAIRS = tuple((a, b) for a, b in product(range(4), repeat=2) if a > b)
Q, H = sp.symbols("q h")


def word_name(word):
    return "".join(LETTERS[letter] for letter in word)


def word_order(word):
    """Degree, number of w/z letters, lexicographic order u<v<w<z."""
    return len(word), sum(letter >= 2 for letter in word), word


class UniversalCubicRules:
    def __init__(self):
        self.rules = {}
        self.corrections = {}
        for position in range(2):
            for pair in LEADING_PAIRS:
                if pair == (1, 0):
                    self.rules[position, pair] = {(0, 1): Q, (0, 0): H}
                    continue
                variables = tuple(
                    sp.Symbol(f"c{position}_{word_name(pair)}_{word_name(binary)}")
                    for binary in BINARY_WORDS
                )
                self.corrections[position, pair] = variables
                self.rules[position, pair] = {
                    pair[::-1]: sp.Integer(1), **dict(zip(BINARY_WORDS, variables))
                }
        self.parameters = (Q, H) + tuple(
            variable for values in self.corrections.values() for variable in values
        )

    def step(self, word, position):
        pair = word[position:position+2]
        assert pair in LEADING_PAIRS
        answer = {
            word[:position]+replacement+word[position+2:]: coefficient
            for replacement, coefficient in self.rules[position, pair].items()
        }
        assert all(word_order(term) < word_order(word) for term in answer)
        return clean(answer)

    @cache
    def normal_word(self, word):
        position = next(
            (i for i in range(len(word)-1) if word[i] > word[i+1]), None
        )
        if position is None:
            return {word: sp.Integer(1)}
        return self.normal_polynomial(self.step(word, position))

    def normal_polynomial(self, polynomial):
        return add(*[
            scale(self.normal_word(word), coefficient)
            for word, coefficient in polynomial.items()
        ])

    def relation(self, word, position):
        return add({word: sp.Integer(1)}, scale(self.step(word, position), -1))


def specialized(polynomial, substitution):
    return clean({word: coefficient.subs(substitution, simultaneous=True)
                  for word, coefficient in polynomial.items()})


def universal_cubic_certificate():
    rules = UniversalCubicRules()
    words = sorted(product(range(4), repeat=3), key=word_order)
    standard = [word for word in words if tuple(sorted(word)) == word]
    nonstandard = [word for word in words if word not in standard]
    assert len(words) == 64 and len(standard) == 20 and len(nonstandard) == 44

    contexts = defaultdict(list)
    for word in words:
        for position in range(2):
            if word[position] > word[position+1]:
                contexts[word].append(position)
    assert sum(map(len, contexts.values())) == 48
    overlaps = [word for word in words if len(contexts.get(word, ())) == 2]
    assert set(map(word_name, overlaps)) == {"wvu", "zvu", "zwu", "zwv"}
    assert len(contexts) == 44

    # One relation context for each nonstandard leading word gives a
    # lower triangular 44-by-44 matrix with diagonal entries all 1.
    # This is a universal unit-pivot certificate, valid after every
    # specialization of the symbolic coefficients.
    selected = [rules.relation(word, contexts[word][0]) for word in nonstandard]
    pivot_matrix = sp.Matrix([
        [relation.get(word, 0) for word in nonstandard] for relation in selected
    ])
    assert pivot_matrix.shape == (44, 44)
    assert all(pivot_matrix[i, i] == 1 for i in range(44))
    assert all(pivot_matrix[i, j] == 0 for i in range(44) for j in range(i+1, 44))
    assert all(not rules.normal_polynomial(relation) for relation in selected)

    residuals = {}
    for word in overlaps:
        first, second = contexts[word]
        left = rules.normal_polynomial(rules.step(word, first))
        right = rules.normal_polynomial(rules.step(word, second))
        residual = add(left, scale(right, -1))
        assert residual and set(residual).issubset(standard)
        alternative = rules.normal_polynomial(rules.relation(word, second))
        assert add(alternative, scale(residual, -1)) == {}
        residuals[word] = residual

    # Every relation context is either one of the 44 universal pivots
    # or one of the four alternate reductions. Thus after eliminating
    # the pivots, the remaining relation matrix has exactly these four
    # columns on the twenty standard words.
    all_reduced = [
        rules.normal_polynomial(rules.relation(word, position))
        for word in words for position in contexts.get(word, ())
    ]
    assert sum(bool(relation) for relation in all_reduced) == 4
    residual_matrix = sp.Matrix([
        [residuals[word].get(standard_word, 0) for word in overlaps]
        for standard_word in standard
    ])
    assert residual_matrix.shape == (20, 4)
    assert not any(value.has(sp.Float) for value in residual_matrix)

    base = {parameter: sp.Integer(0) for parameter in rules.parameters}
    known_specializations = []
    for name, q, h in (
        ("quantum_zero", 0, 0),
        ("quantum_nonzero", sp.Symbol("quantum_parameter"), 0),
        ("jordan", 1, 1),
    ):
        substitution = {**base, Q: sp.sympify(q), H: sp.sympify(h)}
        assert all(not specialized(residual, substitution) for residual in residuals.values())
        known_specializations.append(name)

    d0, d1 = sp.symbols("delta0 delta1")
    naive = {**base, Q: sp.Integer(1)}
    naive[rules.corrections[0, (3, 2)][1]] = d0
    naive[rules.corrections[1, (3, 2)][1]] = d1
    naive_residuals = {
        word_name(word): specialized(residual, naive)
        for word, residual in residuals.items()
    }
    assert naive_residuals["wvu"] == naive_residuals["zvu"] == {}
    assert naive_residuals["zwu"] == {(0, 0, 1): d0-d1}
    assert naive_residuals["zwv"] == {(0, 1, 1): d0-d1}
    naive_matrix = residual_matrix.subs(naive, simultaneous=True)
    assert naive_matrix.subs({d0: 0, d1: 1}).rank() == 2
    assert naive_matrix.subs(d1, d0) == sp.zeros(20, 4)

    a, b, c = sp.symbols("curvature_a curvature_b curvature_c")
    alternating = {**base, Q: sp.Integer(-1)}
    for position in range(2):
        for variable, value in zip(
            rules.corrections[position, (3, 2)], (a, (-1)**position*b, c)
        ):
            alternating[variable] = value
    assert all(not specialized(residual, alternating) for residual in residuals.values())
    known_specializations.append("anticommutative_alternating_curvature")

    standard_counts = []
    for degree in range(9):
        normal_words = list(combinations_with_replacement(range(4), degree))
        assert len(normal_words) == comb(degree+3, 3)
        assert all(
            all(word[i:i+2] not in LEADING_PAIRS for i in range(max(0, degree-1)))
            for word in normal_words
        )
        if degree <= 5:
            exhaustive = [
                word for word in product(range(4), repeat=degree)
                if all(word[i:i+2] not in LEADING_PAIRS for i in range(max(0, degree-1)))
            ]
            assert exhaustive == normal_words
        standard_counts.append(len(normal_words))

    return {
        "generator_order": list(LETTERS),
        "comparison": ["length", "number_of_w_z_letters", "lexicographic_order"],
        "binary_rule": "vu = q*uv + h*u^2",
        "scalar_indeterminates": len(rules.parameters),
        "leading_pairs": [word_name(pair) for pair in LEADING_PAIRS],
        "cubic_overlaps": [word_name(word) for word in overlaps],
        "cubic_relation_contexts": 48,
        "cubic_unit_pivots": 44,
        "unit_pivot_matrix_shape": list(pivot_matrix.shape),
        "unit_pivot_matrix_determinant": 1,
        "cubic_standard_words": [word_name(word) for word in standard],
        "remaining_relation_matrix_shape": list(residual_matrix.shape),
        "universal_cubic_dimension_formula": "20 - rank(overlap_residual_matrix)",
        "universal_overlap_residuals": {
            word_name(word): {word_name(term): str(coefficient)
                              for term, coefficient in sorted(residual.items())}
            for word, residual in residuals.items()
        },
        "standard_word_counts_degrees_0_through_8": standard_counts,
        "exact_specializations_checked": known_specializations,
        "naive_curvature_residuals": {
            name: {word_name(word): str(coefficient) for word, coefficient in poly.items()}
            for name, poly in naive_residuals.items()
        },
        "naive_cubic_dimension_equal_parameters": 20,
        "naive_cubic_dimension_distinct_parameters": 18,
        "scope": (
            "Universal symbolic degree-three calculation and finite word-order checks. "
            "The all-degree PBW/Koszul conclusion uses the Diamond Lemma in the paper. "
            "The Frobenius binary-rank theorem is a separate proof, not a sampled input "
            "or a claim that degree five recognizes arbitrary four-dimensional algebras."
        ),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--certificate-json", type=Path)
    args = parser.parse_args()
    started = perf_counter()
    certificate = universal_cubic_certificate()
    canonical = json.dumps(certificate, sort_keys=True, separators=(",", ":"))
    digest = hashlib.sha256(canonical.encode()).hexdigest()
    if args.certificate_json:
        args.certificate_json.parent.mkdir(parents=True, exist_ok=True)
        args.certificate_json.write_text(json.dumps(certificate, indent=2)+"\n")
    print(f"PASS {perf_counter()-started:.3f}s SHA256 {digest}", flush=True)


if __name__ == "__main__":
    main()
