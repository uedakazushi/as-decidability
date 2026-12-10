#!/usr/bin/env python3
"""A standard quantum-plane obstruction to the Euler derivation criterion.

as-decidability, 2026-12-10 / v0.15.  Python standard library only.

Let A_q = QQ<x,y>/(xy-q*yx), with normal words x^a*y^b.  Their product is

  (x^a*y^b)*(x^c*y^d) = q^(-b*c)*x^(a+c)*y^(b+d).

The single rewriting rule yx -> q^(-1)xy is terminating and has no
overlap ambiguity.  Thus these normal words are a basis for every
invertible q, also over a commutative coefficient ring.  The family over
QQ[q,q^(-1)] is flat.  Over a field each fiber is the standard quadratic
AS-regular plane: its right Koszul complex has differentials (x,y) and
(y,-q*x)^T.  Normal forms give injectivity of the last differential and
ker(x,y)=(y,-q*x)^T A; the left and dual complexes are treated in the
same way.  Together with the Koszul bimodule resolution and Hilbert
series (1-z)^(-2), this gives the usual dimension-two AS assertion.
The dual-number algebra itself is not being claimed to have ordinary
global dimension two over QQ.

This script checks exact QQ linear algebra at q=-1.  Der_2 means
derivations increasing degree by 2; Inn_2 is induced by A_2.  Euler is
the degree-zero derivation E(x)=x,E(y)=y, multiplied by Z(A)_2.
The deformation q=-1+epsilon is computed in QQ[epsilon]/(epsilon^2).
The first-order obstruction of g is ([g,x]/epsilon,[g,y]/epsilon),
with inner corrections ([h,x],[h,y]) at q=-1.  No finite truncation is
used to infer flatness or AS regularity; those are the normal-form and
Koszul arguments stated above.  The example is standard, with no
novelty claim.
"""

import argparse
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
from time import perf_counter


def basis(degree):
    return [(degree-j, j) for j in range(degree+1)]


def monomial(powers):
    return {powers: F(1)}


X = monomial((1, 0))
Y = monomial((0, 1))


def linear_combination(*terms):
    result = {}
    for coefficient, polynomial in terms:
        for powers, value in polynomial.items():
            result[powers] = result.get(powers, F(0)) + coefficient*value
    return {powers: value for powers, value in result.items() if value}


def multiply(left, right, q=F(-1)):
    result = {}
    for (a, b), u in left.items():
        for (c, d), v in right.items():
            powers = (a+c, b+d)
            result[powers] = result.get(powers, F(0)) + u*v*q**(-b*c)
    return {powers: value for powers, value in result.items() if value}


def multiply_deformed(left, right):
    """Constant and epsilon coefficients at q=-1+epsilon.

    q^(-k)=(-1)^k(1+k*epsilon), since epsilon^2=0.
    The input polynomials have coefficients in QQ.
    """
    constant, first = {}, {}
    for (a, b), u in left.items():
        for (c, d), v in right.items():
            powers, k = (a+c, b+d), b*c
            coefficient = u*v*((-1)**k)
            constant[powers] = constant.get(powers, F(0)) + coefficient
            first[powers] = first.get(powers, F(0)) + k*coefficient
    return ({powers: value for powers, value in constant.items() if value},
            {powers: value for powers, value in first.items() if value})


def commutator(left, right, q=F(-1)):
    return linear_combination((1, multiply(left, right, q)),
                              (-1, multiply(right, left, q)))


def commutator_defect(left, right):
    a0, a1 = multiply_deformed(left, right)
    b0, b1 = multiply_deformed(right, left)
    assert a0 == b0  # The old element must commute with the generator.
    return linear_combination((1, a1), (-1, b1))


def coordinates(polynomial, degree):
    assert all(a+b == degree for a, b in polynomial)
    return [polynomial.get(powers, F(0)) for powers in basis(degree)]


def polynomial(vector, degree):
    return {powers: F(value) for powers, value in zip(basis(degree), vector) if value}


def pair_coordinates(dx, dy):
    return coordinates(dx, 3) + coordinates(dy, 3)


def from_columns(columns, row_count):
    assert all(len(column) == row_count for column in columns)
    return [[F(column[i]) for column in columns] for i in range(row_count)]


def join(*matrices):
    assert len({len(matrix) for matrix in matrices}) == 1
    return [sum((list(matrix[i]) for matrix in matrices), [])
            for i in range(len(matrices[0]))]


def rref(matrix):
    a = [[F(value) for value in row] for row in matrix]
    columns = len(a[0]) if a else 0
    assert all(len(row) == columns for row in a)
    pivots = []
    for column in range(columns):
        row = len(pivots)
        pivot = next((i for i in range(row, len(a)) if a[i][column]), None)
        if pivot is None:
            continue
        a[row], a[pivot] = a[pivot], a[row]
        divisor = a[row][column]
        a[row] = [value/divisor for value in a[row]]
        for i in range(len(a)):
            if i != row and a[i][column]:
                multiplier = a[i][column]
                a[i] = [u-multiplier*v for u, v in zip(a[i], a[row])]
        pivots.append(column)
    return a, pivots


def rank(matrix):
    return len(rref(matrix)[1])


def nullspace(matrix):
    reduced, pivots = rref(matrix)
    columns = len(matrix[0])
    free = [i for i in range(columns) if i not in pivots]
    vectors = []
    for column in free:
        vector = [F(0)]*columns
        vector[column] = F(1)
        for row, pivot in enumerate(pivots):
            vector[pivot] = -reduced[row][column]
        vectors.append(vector)
    return from_columns(vectors, columns)


def matrix_product(left, right):
    assert len(left[0]) == len(right)
    columns = len(right[0])
    return [[sum((left[i][k]*right[k][j] for k in range(len(right))), F(0))
             for j in range(columns)] for i in range(len(left))]


def is_zero(matrix):
    return all(not value for row in matrix for value in row)


def derivation_relation(dx, dy):
    # Differentiate xy+yx=0 at q=-1.
    return linear_combination((1, multiply(dx, Y)), (1, multiply(X, dy)),
                              (1, multiply(dy, X)), (1, multiply(Y, dx)))


def serialized(matrix):
    return [[int(value) if value.denominator == 1 else str(value)
             for value in row] for row in matrix]


def compute_certificate():
    # Differentiate the defining relation for all eight possible images.
    derivation_columns = []
    for generator in range(2):
        for powers in basis(3):
            dx = monomial(powers) if generator == 0 else {}
            dy = monomial(powers) if generator == 1 else {}
            derivation_columns.append(coordinates(derivation_relation(dx, dy), 4))
    constraint = from_columns(derivation_columns, 5)
    expected = [[0, 0, 0, 0, 2, 0, 0, 0],
                [0, 0, 0, 0, 0, 0, 0, 0],
                [0, 2, 0, 0, 0, 0, 2, 0],
                [0, 0, 0, 0, 0, 0, 0, 0],
                [0, 0, 0, 2, 0, 0, 0, 0]]
    assert constraint == expected and rank(constraint) == 3
    derivations = nullspace(constraint)
    assert len(derivations[0]) == 5 and is_zero(matrix_product(constraint, derivations))

    inner = from_columns([
        pair_coordinates(commutator(monomial(powers), X),
                         commutator(monomial(powers), Y))
        for powers in basis(2)], 8)
    assert rank(inner) == 1
    assert is_zero(matrix_product(constraint, inner))
    centers = nullspace(inner)
    assert centers == [[1, 0], [0, 0], [0, 1]]
    center_polynomials = [polynomial([row[j] for row in centers], 2) for j in range(2)]
    euler = from_columns([pair_coordinates(multiply(g, X), multiply(g, Y))
                          for g in center_polynomials], 8)
    assert rank(euler) == 2 and rank(join(inner, euler)) == 3
    assert is_zero(matrix_product(constraint, euler))

    # Verify the deformed defining relation itself in the dual numbers.
    xy0, xy1 = multiply_deformed(X, Y)
    yx0, yx1 = multiply_deformed(Y, X)
    assert not linear_combination((1, xy0), (1, yx0))
    assert not linear_combination((1, xy1), (1, yx1), (-1, yx0))

    defects = from_columns([
        pair_coordinates(commutator_defect(g, X), commutator_defect(g, Y))
        for g in center_polynomials], 8)
    assert defects == [[0, 0], [0, 0], [0, 2], [0, 0],
                       [0, 0], [-2, 0], [0, 0], [0, 0]]
    assert is_zero(matrix_product(constraint, defects))
    assert rank(join(inner, defects))-rank(inner) == 2
    assert rank(join(inner, euler, defects)) == 5

    # g+epsilon*h is central iff defect(g)+ad(h)=0.  Check all g in Z_2
    # and all h in A_2 simultaneously, rather than just two trial lifts.
    lift_equations = join(defects, inner)
    lift_solutions = nullspace(lift_equations)
    assert rank(lift_equations) == 3 and len(lift_solutions[0]) == 2
    reduction_to_old_center = lift_solutions[:2]
    assert rank(reduction_to_old_center) == 0
    individual_lifts = [rank(join(inner, [[row[j]] for row in defects])) == rank(inner)
                        for j in range(2)]
    assert individual_lifts == [False, False]

    # Independent basis description, convenient for checking the result
    # by hand.  The pair denotes (D(x),D(y)).
    named_basis = [
        ('D1', monomial((3, 0)), {}),
        ('D2', monomial((2, 1)), {(1, 2): F(-1)}),
        ('D3', monomial((1, 2)), {}),
        ('D4', {}, monomial((2, 1))),
        ('D5', {}, monomial((0, 3)))]
    explicit = from_columns([pair_coordinates(dx, dy) for _, dx, dy in named_basis], 8)
    assert rank(explicit) == 5 and is_zero(matrix_product(constraint, explicit))
    assert [row[1] for row in inner] == [-2*row[1] for row in explicit]
    assert [row[0] for row in euler] == [row[0]+row[3] for row in explicit]
    assert [row[1] for row in euler] == [row[2]+row[4] for row in explicit]
    assert [row[0] for row in defects] == [-2*row[3] for row in explicit]
    assert [row[1] for row in defects] == [2*row[2] for row in explicit]

    return {
        'field': 'QQ', 'algebra': 'xy-q*yx=0', 'base_parameter': -1,
        'deformation': 'q=-1+epsilon, epsilon^2=0',
        'normal_form': 'x^a*y^b, product coefficient q^(-b*c)',
        'basis_degree_2': ['x^2', 'xy', 'y^2'],
        'basis_degree_3': ['x^3', 'x^2y', 'xy^2', 'y^3'],
        'derivation_coordinates': ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h'],
        'derivation_relation': '2*e*x^4+2*(b+g)*x^2*y^2+2*d*y^4',
        'dimensions': {
            'Der_2': 5, 'Inn_2': 1, 'Z_2': 2, 'Z_2_Euler': 2,
            'Inn_2_plus_Z_2_Euler': 3, 'Der_2_mod_Inn_2': 4,
            'Der_2_mod_Inn_2_plus_Z_2_Euler': 2,
            'center_obstruction_rank_mod_inner': 2,
            'center_obstruction_rank_mod_inner_and_Euler': 2,
            'center_lift_kernel': 0,
            'central_dual_number_degree_2_QQ_dimension': 2,
            'center_reduction_image': 0},
        'individual_center_lifts': {'x^2': individual_lifts[0], 'y^2': individual_lifts[1]},
        'explicit_derivations': {
            'D1': ['x^3', '0'], 'D2': ['x^2y', '-xy^2'],
            'D3': ['xy^2', '0'], 'D4': ['0', 'x^2y'], 'D5': ['0', 'y^3']},
        'identities': {
            'ad_xy': '-2*D2', 'x2_Euler': 'D1+D4', 'y2_Euler': 'D3+D5',
            'defect_x2': '-2*D4', 'defect_y2': '2*D3',
            'degree_2_dual_number_center': 'epsilon*span_QQ{x^2,y^2}'},
        'matrices': {name: serialized(matrix) for name, matrix in (
            ('derivation_constraint', constraint), ('derivation_kernel', derivations),
            ('explicit_derivation_basis', explicit), ('inner', inner),
            ('center_basis', centers), ('Euler', euler), ('center_defects', defects),
            ('lift_equations', lift_equations), ('lift_solutions', lift_solutions))},
        'scope': 'Exact degree-2 derivation and center-lifting obstruction. '
                 'The PBW/Koszul proof gives the flat quantum-plane family with '
                 'AS-regular field fibers; AS regularity of the coefficient '
                 'dual-number algebra as a QQ-algebra is not asserted. '
                 'The Euler spanning condition is not automatic, and no nonzero '
                 'old quadratic center lifts. This is a standard example.'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--certificate-json', type=Path)
    args = parser.parse_args()
    started = perf_counter()
    certificate = compute_certificate()
    canonical = json.dumps(certificate, sort_keys=True, separators=(',', ':'))
    digest = hashlib.sha256(canonical.encode()).hexdigest()
    if args.certificate_json:
        args.certificate_json.parent.mkdir(parents=True, exist_ok=True)
        args.certificate_json.write_text(json.dumps(certificate, indent=2, sort_keys=True)+'\n')
    print(json.dumps({'status': 'PASS', 'elapsed_seconds': round(perf_counter()-started, 6),
                      'dimensions': certificate['dimensions'],
                      'identities': certificate['identities'],
                      'certificate_sha256': digest}, indent=2))


if __name__ == '__main__':
    main()
