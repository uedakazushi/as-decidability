#!/usr/bin/env python3
"""Exact Diamond and Frobenius checks for the two-way weight family.

The coefficient ring is Q[u,v,b,c]/(v^2-u^2+bc). The ten quadratic
relations acquire one cubic reduction y^3=bu xyz. Every inclusion/overlap
ambiguity and all top pairings are checked. Contraction-rank openness and
Koszulity are proved in the manuscript, not inferred from this finite test.
Run: python3 code/verify_weight_feedback.py (requires sympy).
"""

from functools import lru_cache
from itertools import product
import json
import sympy as sp

u, v, b, c = sp.symbols("u v b c")
PARAMETER_RELATION = v**2 - u**2 + b*c
X, Y, W, Z = range(4)


@lru_cache(None)
def coefficient(value):
    return sp.reduced(sp.expand(value), [PARAMETER_RELATION], v, u, b, c)[1]


# Degree lexicographic order x < y < w < z makes every rule decreasing.
RULES = {
    (X, X): {}, (Z, Z): {}, (Y, W): {}, (W, Y): {},
    (Y, X): {(X, Y): u}, (W, X): {(X, W): v},
    (Z, Y): {(Y, Z): u}, (Z, W): {(W, Z): v},
    (W, W): {(Y, Y): 1, (X, Z): -b},
    (Z, X): {(X, Z): -u**2, (Y, Y): c},
    (Y, Y, Y): {(X, Y, Z): b*u},
}


def clean(poly):
    return {word: scalar for word, value in poly.items()
            if (scalar := coefficient(value)) != 0}


def reductions(word):
    for position in range(len(word)):
        for leading in RULES:
            if word[position:position+len(leading)] == leading:
                yield position, leading


@lru_cache(None)
def normal(word):
    choices = list(reductions(word))
    return reduce_at(word, *choices[0]) if choices else {word: sp.Integer(1)}


def reduce_at(word, position, leading):
    answer = {}
    for replacement, scalar in RULES[leading].items():
        new_word = word[:position] + replacement + word[position+len(leading):]
        for terminal, factor in normal(new_word).items():
            answer[terminal] = answer.get(terminal, 0) + scalar*factor
    return clean(answer)


def irreducible(word):
    return not any(reductions(word))


def main():
    ambiguities = set()
    for left in RULES:
        for right in RULES:
            for offset in range(len(left)):
                overlap = min(len(left)-offset, len(right))
                if left[offset:offset+overlap] != right[:overlap]:
                    continue
                word = left + right[overlap:]
                if offset == 0 and left == right:
                    continue
                first, second = reduce_at(word, 0, left), reduce_at(word, offset, right)
                difference = dict(first)
                for terminal, scalar in second.items():
                    difference[terminal] = difference.get(terminal, 0) - scalar
                assert not clean(difference), ("unresolved ambiguity", word, left, right)
                ambiguities.add((word, 0, left, offset, right))

    basis = {degree: [word for word in product(range(4), repeat=degree)
                      if irreducible(word)] for degree in range(6)}
    dimensions = [len(basis[degree]) for degree in range(6)]
    assert dimensions == [1, 4, 6, 4, 1, 0], dimensions
    top = (X, Y, Y, Z)
    assert basis[4] == [top]

    determinants = []
    for degree in range(5):
        matrix = sp.Matrix([[normal(left+right).get(top, 0)
                             for right in basis[4-degree]] for left in basis[degree]])
        determinant = sp.factor(coefficient(matrix.det()))
        # Pre-determined from the triangular pairing blocks, checked exactly.
        expected = [1, u**3*v**3, -u**6*v**6, u**3*v**3, 1][degree]
        assert coefficient(determinant-expected) == 0, (degree, determinant, expected)
        determinants.append(str(expected))

    t = sp.symbols("t")
    specialization = {u: 1+t**2, v: 1-t**2, b: 2*t, c: 2*t}
    assert sp.expand(PARAMETER_RELATION.subs(specialization)) == 0
    print(json.dumps({
        "coefficient_ring": "Q[u,v,b,c]/(v^2-u^2+bc)",
        "quadratic_rules": 10,
        "additional_cubic_rule": "y^3=bu*xyz",
        "critical_ambiguities": len(ambiguities),
        "graded_dimensions_through_5": dimensions,
        "top_pairing_determinants": determinants,
        "quantum_specialization": "u=1+t^2,v=1-t^2,b=c=2t; t=0",
        "result": "PASS",
    }, sort_keys=True))


if __name__ == "__main__":
    main()
