#!/usr/bin/env python3
"""Finite exact checks supporting the weight end-module results.

Reuses the tracked normal form and diagonal-kernel implementation. It
checks the rank-one periodic module and its nonquadratic endomorphism
space over Q, both extreme multiplication maps in the quadratic dual
through a stated finite degree over F_p, and the four excluded Klein
factors at their explicit rank-two points. No all-degree regularity or
Koszul descent is inferred from these computations.
"""

import argparse
from itertools import combinations, product
import json
from math import comb

import sympy as sp

from verify_weight_feedback import normal, irreducible, u, v, b, c
from verify_weight_diagonal import diagonal_kernels, feedback_example, kernel_mod
from verify_klein_family import family_input
from verify_klein_rank_locus import evaluation_matrix


def check_end_module():
    parameters = {u: 5, v: 3, b: 4, c: 4}
    basis = [word for n in range(5) for word in product(range(4), repeat=n)
             if irreducible(word)]
    index = {word: i for i, word in enumerate(basis)}

    def matrix_of_products(side):
        matrix = sp.zeros(len(basis))
        for column, word in enumerate(basis):
            word = (0,)+word if side == "left" else word+(0,)
            for target, coefficient in normal(word).items():
                matrix[index[target], column] += coefficient.subs(parameters)
        return matrix

    left, right = [matrix_of_products(side) for side in ("left", "right")]
    assert left*left == right*right == sp.zeros(16)
    assert left.rank() == right.rank() == 8
    prefixed = [i for i, word in enumerate(basis) if word and word[0] == 0]
    assert len(prefixed) == 8
    assert all(not left[i, j] for i in range(16) if i not in prefixed
               for j in range(16))
    keep = [i for i in range(16) if i not in prefixed]
    right_on_m = right.extract(keep, keep)
    assert right_on_m.rank() == 1
    end_dimensions = []
    positive_ext_dimensions = []
    for degree in range(4):
        current = [j for j, i in enumerate(keep) if len(basis[i]) == degree]
        preceding = [j for j, i in enumerate(keep) if len(basis[i]) == degree-1]
        kernel_dimension = len(current)-right_on_m[:, current].rank()
        image_dimension = right_on_m[current, preceding].rank()
        end_dimensions.append(kernel_dimension)
        positive_ext_dimensions.append(kernel_dimension-image_dimension)
    assert end_dimensions == [1, 2, 3, 1]
    assert positive_ext_dimensions == [1, 2, 2, 1]
    degree_one = [j for j, i in enumerate(keep) if len(basis[i]) == 1]
    kernel_one = right_on_m[:, degree_one].nullspace()
    z_row = next(j for j, k in enumerate(degree_one) if basis[keep[k]] == (3,))
    assert len(kernel_one) == 2 and all(vector[z_row] == 0 for vector in kernel_one)
    top_m = keep.index(index[(1, 1, 3)])
    assert right_on_m[:, top_m] == sp.zeros(8, 1)
    return {"field": "Q", "left_and_right_x_rank": 8,
            "right_x_on_M_rank": 1, "End_internal_dimensions": end_dimensions,
            "positive_Ext_dimensions_before_shift": positive_ext_dimensions}


def check_dual_extremes(last_degree, prime):
    mu, weights, e2_weights = feedback_example(prime)
    reports = []
    # K_n(E) embeds in K_{n-1}(E) tensor V. Evaluation of the last
    # letter is dual to right multiplication in A. Reversing E turns
    # left multiplication in A into this same calculation.
    for side, multiplication, letter in (
            ("right_X", mu, 0), ("left_Z", mu.transpose(1, 0, 2), 3)):
        previous_dimension = len(weights)
        for degree, kernel_weights, inclusion, _ in diagonal_kernels(
                multiplication, weights, e2_weights, last_degree, prime):
            contraction = inclusion[letter::len(weights), :]
            assert contraction.shape[0] == previous_dimension
            annihilator_dimension = kernel_mod(contraction.T, prime).shape[1]
            assert annihilator_dimension == 0
            assert len(kernel_weights) == comb(degree+5, 5)
            reports.append({"map": side, "source_degree": degree-1,
                            "source_dimension": previous_dimension,
                            "annihilator_dimension": annihilator_dimension})
            previous_dimension = len(kernel_weights)
    return {"field": f"F_{prime}", "finite_checks": reports}


def check_excluded_factors():
    parameter = sp.Symbol("t")
    coordinates = sp.symbols("x:4")
    _, relations, _ = family_input(parameter)
    inputs = [
        (sp.Rational(1, 2), 1, [1, 0, 1/sp.sqrt(3), 0], 1),
        (sp.Rational(14, 25), 1, [1, 0, 0, 1/sp.sqrt(10)], 1),
        (sp.Rational(4, 3), 3, [1, 0, 1/sp.sqrt(2), 0], 25),
        (sp.Rational(25, 21), 3, [1, 0, 0, sp.sqrt(sp.Rational(5, 3))], 25),
    ]
    reports = []
    for value, position, point, expected in inputs:
        matrix, _ = evaluation_matrix(relations[position], coordinates)
        matrix = matrix.subs({parameter: value, **dict(zip(coordinates, point))})
        for rows in combinations(range(6), 3):
            for columns in combinations(range(4), 3):
                assert sp.simplify(matrix.extract(rows, columns).det()) == 0
        minor = sp.simplify(matrix.extract([1, 2], [0, 1]).det())
        assert minor == expected
        reports.append({"parameter": str(value), "position": position,
                        "zero_three_minors": 80, "nonzero_two_minor": str(minor),
                        "evaluation_rank": 2})
    return reports


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-degree", type=int, default=5)
    parser.add_argument("--prime", type=int, default=1009)
    args = parser.parse_args()
    assert 2 <= args.max_degree <= 6
    assert 5 < args.prime < 10000 and sp.isprime(args.prime)
    print(json.dumps({"end_module": check_end_module(), "result": "PASS"}), flush=True)
    print(json.dumps({"dual_extremes": check_dual_extremes(args.max_degree, args.prime),
                      "result": "PASS"}), flush=True)
    print(json.dumps({"excluded_factors": check_excluded_factors(),
                      "result": "PASS"}), flush=True)


if __name__ == "__main__":
    main()
