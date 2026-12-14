#!/usr/bin/env python3
"""Compressed diagonal Tor, with an exact finite-field example.

K_r=ker(K_{r-1} tensor V -> K_{r-2} tensor E_2) uses only the preceding
two inclusions and quadratic multiplication. No full bar or tensor power.
The example is the two-way family (u,v,b,c)=(5,3,4,4), ordinarily tensored with an
exterior algebra on two letters. It is known Koszul; it does not exhibit
actual cancellation. All kernel calculations are exact over F_p.
Run: python3 code/verify_weight_diagonal.py --max-degree 7 --prime 1009
Dependencies: numpy, sympy, verify_weight_feedback.py in this directory.
"""

import argparse
from itertools import product
from math import comb
import json
import numpy as np
import sympy as sp
from verify_weight_feedback import normal, irreducible, u, v, b, c


def kernel_mod(matrix, prime):
    matrix = np.array(matrix, dtype=np.int64, copy=True) % prime
    rows, columns = matrix.shape
    pivots = []
    rank = 0
    for column in range(columns):
        possible = np.flatnonzero(matrix[rank:, column])
        if not len(possible):
            continue
        pivot = rank + int(possible[0])
        matrix[[rank, pivot]] = matrix[[pivot, rank]]
        matrix[rank] = matrix[rank]*pow(int(matrix[rank, column]), -1, prime) % prime
        factors = matrix[:, column].copy()
        factors[rank] = 0
        matrix = (matrix-factors[:, None]*matrix[rank][None, :]) % prime
        pivots.append(column)
        rank += 1
        if rank == rows:
            break
    free = [column for column in range(columns) if column not in set(pivots)]
    answer = np.zeros((columns, len(free)), dtype=np.int64)
    answer[free, np.arange(len(free))] = 1
    for row, pivot in enumerate(pivots):
        answer[pivot] = -matrix[row, free] % prime
    return answer


def diagonal_kernels(mu, letter_weights, degree_two_weights, last_degree, prime):
    """Yield degree, weights, inclusions, and weightwise matrix sizes.

    mu[i,j,k] records e_i e_j. The degree-r inclusion has rows indexed by
    (K_{r-1} basis, V basis). All weights are integers, preserved by mu.
    """
    d = len(letter_weights)
    older_weights = np.array([0], dtype=int)
    previous_weights = np.array(letter_weights, dtype=int)
    inclusion = np.eye(d, dtype=np.int64)
    e2_weights = np.array(degree_two_weights, dtype=int)
    for degree in range(2, last_degree+1):
        older, previous, e2 = len(older_weights), len(previous_weights), len(e2_weights)
        embedded = inclusion.reshape(older, d, previous)
        linear_map = np.zeros((older, e2, previous, d), dtype=np.int64)
        for left in range(d):
            for right in range(d):
                for output in np.flatnonzero(mu[left, right]):
                    linear_map[:, output, :, right] += int(mu[left, right, output])*embedded[:, left, :]
        linear_map = linear_map.reshape(older*e2, previous*d) % prime
        row_weights = (older_weights[:, None]+e2_weights[None, :]).ravel()
        column_weights = (previous_weights[:, None]+np.array(letter_weights)[None, :]).ravel()
        pieces, new_weights, shapes = [], [], {}
        for weight in sorted(set(column_weights)):
            rows = np.flatnonzero(row_weights == weight)
            columns = np.flatnonzero(column_weights == weight)
            block = linear_map[np.ix_(rows, columns)]
            basis = kernel_mod(block, prime)
            assert not np.any((block @ basis) % prime)
            padded = np.zeros((previous*d, basis.shape[1]), dtype=np.int64)
            padded[columns] = basis
            pieces.append(padded)
            new_weights.extend([int(weight)]*basis.shape[1])
            shapes[int(weight)] = [len(rows), len(columns), basis.shape[1]]
        inclusion = np.concatenate(pieces, axis=1)
        older_weights, previous_weights = previous_weights, np.array(new_weights, dtype=int)
        yield degree, previous_weights, inclusion, shapes


def feedback_example(prime):
    old_degree_two = [word for word in product(range(4), repeat=2) if irreducible(word)]
    basis = [(word, ()) for word in old_degree_two]
    basis += [((letter,), (extra,)) for letter in range(4) for extra in range(2)]
    basis += [((), (0, 1))]
    index = {label: i for i, label in enumerate(basis)}
    weights = [-1, 0, 0, 1, 0, 0]
    e2_weights = [sum(weights[letter] for letter in word) for word, _ in basis]
    mu = np.zeros((6, 6, 15), dtype=np.int64)
    parameters = {u: 5, v: 3, b: 4, c: 4}
    for left in range(6):
        for right in range(6):
            if left < 4 and right < 4:
                terms = {(word, ()): int(value.subs(parameters))
                         for word, value in normal((left, right)).items()}
            elif left < 4:
                terms = {((left,), (right-4,)): 1}
            elif right < 4:
                terms = {((right,), (left-4,)): 1}
            elif left == right:
                terms = {}
            else:
                terms = {((), (0, 1)): 1 if left < right else -1}
            for label, value in terms.items():
                assert weights[left]+weights[right] == e2_weights[index[label]]
                mu[left, right, index[label]] = value % prime
    return mu, weights, e2_weights


def expected_weight_dimension(degree, weight):
    return sum(comb(degree-left-right+3, 3)
               for left in range(degree+1) for right in range(degree-left+1)
               if right-left == weight)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-degree", type=int, default=7)
    parser.add_argument("--prime", type=int, default=1009)
    args = parser.parse_args()
    assert 2 <= args.max_degree <= 8, "use degrees 2..8 for the included example"
    assert 5 < args.prime < 10000 and sp.isprime(args.prime)
    mu, weights, e2_weights = feedback_example(args.prime)
    for degree, kernel_weights, _, shapes in diagonal_kernels(
            mu, weights, e2_weights, args.max_degree, args.prime):
        assert len(kernel_weights) == comb(degree+5, 5)
        for weight, (rows, columns, dimension) in shapes.items():
            assert dimension == expected_weight_dimension(degree, weight)
        print(json.dumps({"degree": degree, "field": f"F_{args.prime}",
                          "total_diagonal_dimension": len(kernel_weights),
                          "weight_zero_rows_columns_kernel": shapes[0],
                          "result": "PASS"}, sort_keys=True), flush=True)


if __name__ == "__main__":
    main()
