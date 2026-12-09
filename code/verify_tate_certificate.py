#!/usr/bin/env python3
"""Finite polynomial checks for the hypersurface Tate resolution (2026-12-10).

For S = Q[x_1,...,x_d], 0 != f in S_m, m >= 3, write
    f = sum_i x_i h_i,       h_i = sum_j x_j h_ij.
On the 2^d-dimensional exterior space let c_i be contraction and w_i
left exterior multiplication.  The formal central variable z represents
lowering the divided-power index, with no numerical coefficient:
    D = sum_i x_i c_i + z sum_i h_i w_i,
    X_i = c_i - z sum_j h_ij w_j.
This checks D^2=fz, {D,X_i}=0, the Clifford relations, minimality, and
the augmentation of X_i giving every exterior dual basis vector.

These identities encode every divided-power level; this is not a truncated
bar computation.  Exactness additionally uses the mathematical argument:
the Koszul complex over S is exact, f is regular, and the divided-power
filtration has E_1=(k + k[w]) tensor Gamma(t), with d_1(t^[q])=w t^[q-1].
Thus only k survives.  The finite checks are not a formal proof of that
argument.  Since m >= 3, X_i reduces to c_i modulo (x_1,...,x_d); together
with U=lowering t these chain maps give all Yoneda basis elements.

Default: Fermat quartic in four variables and the universal quartic with
35 independent coefficient variables.  The universal family's allowed
coefficient locus excludes the origin; smoothness is not assumed.
Only the Python standard library is required.
"""

import argparse
from itertools import combinations
import json


def add(*polynomials):
    result = {}
    for polynomial in polynomials:
        for monomial, coefficient in polynomial.items():
            result[monomial] = result.get(monomial, 0) + coefficient
            if not result[monomial]:
                del result[monomial]
    return result


def scale(polynomial, scalar):
    return {monomial: scalar * coefficient
            for monomial, coefficient in polynomial.items()
            if scalar * coefficient}


def multiply(left, right):
    result = {}
    for alpha, a in left.items():
        for beta, b in right.items():
            monomial = tuple(x + y for x, y in zip(alpha, beta))
            result[monomial] = result.get(monomial, 0) + a * b
            if not result[monomial]:
                del result[monomial]
    return result


def compositions(total, length):
    if length == 1:
        yield (total,)
        return
    for first in range(total + 1):
        for rest in compositions(total - first, length - 1):
            yield (first,) + rest


def matrix_add(*matrices):
    result = {}
    for matrix in matrices:
        for position, value in matrix.items():
            new = add(result.get(position, {}), value)
            if new:
                result[position] = new
            else:
                result.pop(position, None)
    return result


def matrix_scale(matrix, polynomial):
    result = {}
    for position, value in matrix.items():
        new = multiply(value, polynomial)
        if new:
            result[position] = new
    return result


def matrix_multiply(left, right):
    right_rows = {}
    for (row, column), value in right.items():
        right_rows.setdefault(row, []).append((column, value))
    result = {}
    for (row, middle), a in left.items():
        for column, b in right_rows.get(middle, ()):
            position = (row, column)
            new = add(result.get(position, {}), multiply(a, b))
            if new:
                result[position] = new
            else:
                result.pop(position, None)
    return result


def anticommutator(left, right):
    return matrix_add(matrix_multiply(left, right),
                      matrix_multiply(right, left))


def augment(matrix, d):
    result = {}
    for position, value in matrix.items():
        new = {monomial: coefficient
               for monomial, coefficient in value.items()
               if not any(monomial[:d])}
        if new:
            result[position] = new
    return result


def exterior_operator(d, index, wedge, one):
    result = {}
    bit = 1 << index
    for mask in range(1 << d):
        present = bool(mask & bit)
        if present == wedge:
            continue
        sign = (-1) ** (mask & (bit - 1)).bit_count()
        result[(mask ^ bit, mask)] = scale(one, sign)
    return result


def split_by_variable(polynomial, d):
    result = [{} for _ in range(d)]
    for monomial, coefficient in polynomial.items():
        index = next((i for i in range(d) if monomial[i]), None)
        assert index is not None, "positive x-degree is required"
        reduced = list(monomial)
        reduced[index] -= 1
        result[index][tuple(reduced)] = coefficient
    return result


def check(d, m, universal):
    exponents = (list(compositions(m, d)) if universal else
                 [tuple(m if i == j else 0 for i in range(d))
                  for j in range(d)])
    parameter_count = len(exponents) if universal else 0
    variable_count = d + 1 + parameter_count
    zero = (0,) * variable_count
    one = {zero: 1}

    def variable(index):
        monomial = list(zero)
        monomial[index] = 1
        return {tuple(monomial): 1}

    x = [variable(i) for i in range(d)]
    z = variable(d)
    f = {}
    for index, exponent in enumerate(exponents):
        monomial = list(exponent) + [0] * (variable_count - d)
        if universal:
            monomial[d + 1 + index] = 1
        f[tuple(monomial)] = 1
    h = split_by_variable(f, d)
    hh = [split_by_variable(value, d) for value in h]
    assert add(*(multiply(x[i], h[i]) for i in range(d))) == f
    for i in range(d):
        assert add(*(multiply(x[j], hh[i][j]) for j in range(d))) == h[i]
        assert all(sum(alpha[:d]) == m - 1 for alpha in h[i])
        assert all(sum(alpha[:d]) == m - 2
                   for value in hh[i] for alpha in value)

    size = 1 << d
    identity = {(i, i): one for i in range(size)}
    contraction = [exterior_operator(d, i, False, one) for i in range(d)]
    wedge = [exterior_operator(d, i, True, one) for i in range(d)]
    koszul = matrix_add(*(matrix_scale(contraction[i], x[i]) for i in range(d)))
    homotopy = matrix_add(*(matrix_scale(wedge[i], h[i]) for i in range(d)))
    differential = matrix_add(koszul, matrix_scale(homotopy, z))
    xi = [matrix_add(contraction[i], matrix_scale(
        matrix_add(*(matrix_scale(wedge[j], hh[i][j]) for j in range(d))),
        scale(z, -1))) for i in range(d)]

    assert not matrix_multiply(koszul, koszul), "Koszul square"
    assert not matrix_multiply(homotopy, homotopy), "nullhomotopy square"
    assert anticommutator(koszul, homotopy) == matrix_scale(identity, f)
    assert matrix_multiply(differential, differential) == matrix_scale(
        identity, multiply(f, z)), "curvature D^2=fz"
    assert not augment(differential, d), "minimality"

    for i in range(d):
        assert not anticommutator(differential, xi[i]), "Yoneda chain map"
        assert augment(xi[i], d) == contraction[i], "linear Ext lift"
        assert matrix_multiply(xi[i], xi[i]) == matrix_scale(
            identity, scale(multiply(hh[i][i], z), -1)), "square relation"
    for i, j in combinations(range(d), 2):
        expected = scale(multiply(add(hh[i][j], hh[j][i]), z), -1)
        assert anticommutator(xi[i], xi[j]) == matrix_scale(
            identity, expected), "mixed Clifford relation"

    # With increasing contractions applied first, epsilon X_I is the exact
    # exterior dual basis vector.  U^q lowers t^[q] to 1 for every q >= 0.
    for mask in range(size):
        product = identity
        for i in range(d):
            if mask & (1 << i):
                product = matrix_multiply(contraction[i], product)
        row = {column: value for (r, column), value in product.items() if r == 0}
        assert row == {mask: one}, "Yoneda exterior dual basis"

    return {
        "family": "universal homogeneous" if universal else "Fermat",
        "variables": d,
        "relation_degree": m,
        "coefficient_parameters": parameter_count,
        "allowed_locus": "coefficient vector nonzero" if universal else "single point",
        "exterior_matrix_size": size,
        "exterior_yoneda_basis_size": size,
        "identities": ["f=sum x_i h_i", "h_i=sum x_j h_ij",
                       "Koszul square zero", "homotopy square zero",
                       "Koszul-homotopy anticommutator f",
                       "D^2=fz", "{D,X_i}=0", "Clifford relations",
                       "augmentation D=0", "augmentation X_i=contraction_i",
                       "all exterior dual basis vectors"],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--variables", type=int, default=4)
    parser.add_argument("--degree", type=int, default=4)
    parser.add_argument("--family", choices=("fermat", "universal", "both"), default="both")
    args = parser.parse_args()
    if args.variables < 1 or args.degree < 3:
        parser.error("variables >= 1 and degree >= 3 are required")
    universal_options = ([False, True] if args.family == "both"
                         else [args.family == "universal"])
    results = [check(args.variables, args.degree, universal)
               for universal in universal_options]
    print(json.dumps({
        "status": "PASS",
        "arithmetic": "exact integer polynomial identities",
        "method": "finite exterior matrices with formal divided-power lowering variable",
        "scope": "identities and Yoneda basis data for every tail level; exactness uses the documented Koszul-filtration proof",
        "examples": results,
    }, indent=2))


if __name__ == "__main__":
    main()
