#!/usr/bin/env python3
"""Exact identities for the two-hyperbolic-plane Clifford recognition theorem.

This verifier is independent of the ribbon word-reduction implementations.
In D_square a word is reduced by moving the a,b factor to the left with the
cross anticommutation sign; each factor is then an alternating word.  The
three O(2) x O(2) twisted-trace cases are solved using pivots that are units
in the appropriate Laurent polynomial ring, so exceptional parameter values
are not discarded.  Rank branches are verified by explicit blocks/minors.

The script also verifies the general Clifford norm and cubic-image identities
used in rcc-clifford-central-line, using a separate exterior-algebra model.
It does not replace the arguments proving completeness, regularity, or all-
degree PBW statements; it checks the finite identities used by those proofs.
"""

from __future__ import annotations

from functools import cache
from itertools import combinations, product
import json
from time import perf_counter

import sympy as sp


def clean(value):
    return sp.cancel(value)


@cache
def square_word(word):
    """Return (sign, normal word), or (0, ()), in D_square."""
    inversions = sum(x >= 2 and y < 2
                     for i, x in enumerate(word) for y in word[i + 1:])
    left = tuple(x for x in word if x < 2)
    right = tuple(x for x in word if x >= 2)
    if any(x == y for part in (left, right) for x, y in zip(part, part[1:])):
        return 0, ()
    return (-1) ** inversions, left + right


def alternating(first, length):
    pair = (0, 1) if first < 2 else (2, 3)
    start = pair.index(first)
    return tuple(pair[(start + i) % 2] for i in range(length))


def square_basis(degree):
    answer = []
    for left_degree in range(degree, -1, -1):
        right_degree = degree - left_degree
        lefts = [()] if left_degree == 0 else [
            alternating(0, left_degree), alternating(1, left_degree)]
        rights = [()] if right_degree == 0 else [
            alternating(2, right_degree), alternating(3, right_degree)]
        answer.extend(left + right for left in lefts for right in rights)
    return answer


def word_poly(word):
    sign, normal = square_word(tuple(word))
    return {} if sign == 0 else {normal: sp.Integer(sign)}


def p_add(*polys):
    result = {}
    for poly in polys:
        for word, value in poly.items():
            result[word] = clean(result.get(word, 0) + value)
    return {word: value for word, value in result.items() if value != 0}


def p_scale(poly, scalar):
    return {word: clean(value * scalar) for word, value in poly.items()
            if clean(value * scalar) != 0}


def p_mul(left, right):
    answer = {}
    for u, x in left.items():
        for v, y in right.items():
            sign, word = square_word(u + v)
            if sign:
                answer[word] = clean(answer.get(word, 0) + sign * x * y)
    return {word: value for word, value in answer.items() if value != 0}


def assert_matrix_equal(left, right):
    assert left.shape == right.shape
    assert all(clean(entry) == 0 for entry in left - right), left - right


B2 = [(0, 1), (1, 0), (2, 3), (3, 2),
      (0, 2), (0, 3), (1, 2), (1, 3)]
B3 = square_basis(3)
B4 = square_basis(4)
I4 = {word: i for i, word in enumerate(B4)}


def trace_matrix(nakayama):
    """Rows encode lambda(v z) = lambda(z nu(v))."""
    rows = []
    for generator, z in product(range(4), B3):
        image_generator, scalar = nakayama[generator]
        row = [sp.Integer(0)] * len(B4)
        for word, coefficient in word_poly((generator,) + z).items():
            row[I4[word]] += coefficient
        for word, coefficient in word_poly(z + (image_generator,)).items():
            row[I4[word]] -= scalar * coefficient
        rows.append(row)
    return sp.Matrix(rows)


def laurent_unit(value, parameters):
    value = clean(value)
    if value == 0:
        return False
    if not parameters:
        return value.is_Rational
    numerator, denominator = sp.fraction(value)
    return (len(sp.Poly(numerator, *parameters).terms()) == 1
            and len(sp.Poly(denominator, *parameters).terms()) == 1)


def laurent_polynomial(value, parameters):
    if value == 0:
        return True
    _, denominator = sp.fraction(clean(value))
    return len(sp.Poly(denominator, *parameters).terms()) == 1


def eliminate_unit_columns(matrix, free_columns, parameters):
    """Eliminate only Laurent-unit pivots; retain exceptional equations."""
    rows = [[clean(x) for x in row] for row in matrix.tolist()]
    remaining = set(range(matrix.cols)) - set(free_columns)
    rank = 0
    pivots = []
    while remaining:
        selected = next(((i, j) for j in sorted(remaining)
                         for i in range(rank, matrix.rows)
                         if laurent_unit(rows[i][j], parameters)), None)
        assert selected is not None, (remaining, rows[rank:])
        i, j = selected
        rows[rank], rows[i] = rows[i], rows[rank]
        pivot = rows[rank][j]
        rows[rank] = [clean(x / pivot) for x in rows[rank]]
        for i in range(matrix.rows):
            if i != rank and rows[i][j] != 0:
                coefficient = rows[i][j]
                rows[i] = [clean(x - coefficient * y)
                           for x, y in zip(rows[i], rows[rank])]
        pivots.append(j)
        remaining.remove(j)
        rank += 1
    return sp.Matrix(rows), rank, pivots


def trace_vector(values):
    return sp.Matrix([values.get(word, 0) for word in B4])


def product_pairing(values):
    rows = []
    for u in B2:
        row = []
        for v in B2:
            sign, word = square_word(u + v)
            row.append(0 if sign == 0 else sign * values.get(word, 0))
        rows.append(row)
    return sp.Matrix(rows)


def center_rows(matrix):
    return sp.Matrix.vstack(matrix[0, :] + matrix[1, :],
                            matrix[2, :] + matrix[3, :])


def verify_diagonal_trace():
    alpha, beta = sp.symbols('alpha beta', nonzero=True)
    P, Q, L = sp.symbols('P Q L')
    values = {
        (0, 1, 0, 1): P, (1, 0, 1, 0): P / alpha,
        (2, 3, 2, 3): Q, (3, 2, 3, 2): Q / beta,
        (0, 1, 2, 3): L, (0, 1, 3, 2): L / beta,
        (1, 0, 2, 3): L / alpha,
        (1, 0, 3, 2): L / (alpha * beta),
    }
    equations = trace_matrix([(0, alpha), (1, 1 / alpha),
                              (2, beta), (3, 1 / beta)])
    free_words = [(0, 1, 0, 1), (2, 3, 2, 3), (0, 1, 2, 3)]
    reduced, rank, _ = eliminate_unit_columns(
        equations, [I4[w] for w in free_words], (alpha, beta))
    assert rank == 13
    assert all(x == 0 for x in reduced[rank:, :])
    assert_matrix_equal(equations * trace_vector(values), sp.zeros(48, 1))

    matrix = product_pairing(values)
    N = sp.Matrix([
        [P, 0, L, L / beta],
        [0, P / alpha, L / alpha, L / (alpha * beta)],
        [L, L / alpha, Q, 0],
        [L / beta, L / (alpha * beta), 0, Q / beta],
    ])
    assert_matrix_equal(matrix[:4, :4], N)
    assert_matrix_equal(matrix[:4, 4:], sp.zeros(4))
    assert_matrix_equal(matrix[4:, :4], sp.zeros(4))
    cross = sp.zeros(4)
    for i, value in enumerate([-L, -L / beta, -L / alpha, -L / (alpha * beta)]):
        cross[i, 3 - i] = value
    assert_matrix_equal(matrix[4:, 4:], cross)
    assert clean(cross.det() - L ** 4 / (alpha ** 2 * beta ** 2)) == 0

    schur = N[2:, 2:] - N[2:, :2] * sp.diag(1 / P, alpha / P) * N[:2, 2:]
    expected = sp.diag(Q, Q / beta) - L ** 2 / P * (1 + 1 / alpha) * sp.Matrix([
        [1, 1 / beta], [1 / beta, 1 / beta ** 2]])
    assert_matrix_equal(schur, expected)
    assert clean(schur[0, 1] + L ** 2 * (alpha + 1) / (P * alpha * beta)) == 0
    rows = center_rows(matrix.subs({alpha: -1, Q: 0}))
    assert_matrix_equal(rows[1, :], rows[0, :] * (L * (1 + 1 / beta) / P))

    schur_other = N[:2, :2] - N[:2, 2:] * sp.diag(1 / Q, beta / Q) * N[2:, :2]
    assert clean(schur_other[0, 1] + L ** 2 * (beta + 1) / (Q * alpha * beta)) == 0
    rows_other = center_rows(matrix.subs({beta: -1, P: 0}))
    assert_matrix_equal(rows_other[0, :], rows_other[1, :] * (L * (1 + 1 / alpha) / Q))

    good = matrix.subs({P: 0, Q: 0})
    assert clean(good[:4, :4].extract([0, 2], [0, 2]).det() + L ** 2) == 0
    for rows3, cols3 in product(combinations(range(4), 3), repeat=2):
        assert clean(good[:4, :4].extract(rows3, cols3).det()) == 0
    kernels = [sp.Matrix([-1 / alpha, 1, 0, 0, 0, 0, 0, 0]),
               sp.Matrix([0, 0, -1 / beta, 1, 0, 0, 0, 0])]
    for vector in kernels:
        assert_matrix_equal(good * vector, sp.zeros(8, 1))
        assert_matrix_equal(vector.T * good, sp.zeros(1, 8))
    center_minor = center_rows(good).extract([0, 1], [0, 2]).det()
    assert clean(center_minor + L ** 2 * (alpha + 1) * (beta + 1) / (alpha * beta)) == 0
    return {'unit_pivots': rank, 'trace_parameters': 3,
            'cross_block_determinant': str(sp.factor(cross.det())),
            'center_minor': str(sp.factor(center_minor))}


def verify_reflection_diagonal_trace():
    beta = sp.symbols('beta', nonzero=True)
    C1, C2, Q = sp.symbols('C1 C2 Q')
    values = {
        (0, 1, 0, 2): C1, (0, 1, 0, 3): C2,
        (1, 0, 1, 2): -C1, (1, 0, 1, 3): -C2,
        (2, 3, 2, 3): Q, (3, 2, 3, 2): Q / beta,
    }
    equations = trace_matrix([(1, 1), (0, 1), (2, beta), (3, 1 / beta)])
    free_words = [(0, 1, 0, 2), (0, 1, 0, 3), (2, 3, 2, 3)]
    free = [I4[w] for w in free_words]
    reduced, rank, _ = eliminate_unit_columns(equations, free, (beta,))
    assert rank == 13
    residual = reduced[rank:, free]
    assert all(x == 0 for x in residual[:, 2])
    for value in residual[:, :2]:
        assert laurent_polynomial(clean(value / (beta + 1)), (beta,))
    for j in (0, 1):
        assert any(row[1 - j] == 0 and laurent_unit(clean(row[j] / (beta + 1)), (beta,))
                   for row in residual.tolist())
    assert_matrix_equal(equations.subs(beta, -1) * trace_vector(values).subs(beta, -1),
                        sp.zeros(48, 1))
    assert equations.subs(beta, -1).rank() == 13
    assert_matrix_equal(equations * trace_vector(values).subs({C1: 0, C2: 0}),
                        sp.zeros(48, 1))

    matrix = product_pairing(values).subs(beta, -1)
    U, W, X = [0, 1], [2, 3], [4, 5, 6, 7]
    assert_matrix_equal(matrix.extract(W, W), sp.diag(Q, -Q))
    assert_matrix_equal(matrix.extract(W, U + X), sp.zeros(2, 6))
    assert_matrix_equal(matrix.extract(U + X, W), sp.zeros(6, 2))
    assert_matrix_equal(matrix.extract(X, X), sp.zeros(4))
    assert_matrix_equal(matrix.extract(U, U), sp.zeros(2))
    minors = []
    for j, coefficient in (([0, 1, 2, 3, 4, 6], C1),
                           ([0, 1, 2, 3, 5, 7], C2)):
        determinant = sp.factor(matrix.extract(j, j).det())
        assert clean(determinant / (Q ** 2 * coefficient ** 4)) in (1, -1)
        minors.append(str(determinant))
    for vector in [sp.Matrix([0, 0, 0, 0, C2, -C1, 0, 0]),
                   sp.Matrix([0, 0, 0, 0, 0, 0, C2, -C1])]:
        assert_matrix_equal(matrix * vector, sp.zeros(8, 1))
        assert_matrix_equal(vector.T * matrix, sp.zeros(1, 8))
    # With Q=0 the off-diagonal 2-by-4 block structure has rank at most 4.
    assert_matrix_equal(matrix.subs(Q, 0).extract(W, range(8)), sp.zeros(2, 8))
    assert_matrix_equal(matrix.subs({C1: 0, C2: 0}).extract(U + X, range(8)), sp.zeros(6, 8))
    return {'unit_pivots': rank, 'exceptional_equations': ['(beta+1)*C1', '(beta+1)*C2'],
            'rank_six_minors': minors}


def verify_two_reflections_trace():
    C, D = sp.symbols('C D')
    values = dict(zip(
        [(0, 1, 0, 2), (0, 1, 0, 3), (1, 0, 1, 2), (1, 0, 1, 3),
         (0, 2, 3, 2), (0, 3, 2, 3), (1, 2, 3, 2), (1, 3, 2, 3)],
        [C, -C, -C, C, D, -D, -D, D]))
    equations = trace_matrix([(1, 1), (0, 1), (3, 1), (2, 1)])
    reduced, rank, _ = eliminate_unit_columns(
        equations, [I4[(0, 1, 0, 2)], I4[(0, 2, 3, 2)]], ())
    assert rank == 14
    assert all(value == 0 for value in reduced[rank:, :])
    assert_matrix_equal(equations * trace_vector(values), sp.zeros(48, 1))
    rows = center_rows(product_pairing(values))
    common = sp.Matrix([[0, 0, 0, 0, 1, -1, -1, 1]])
    assert_matrix_equal(rows[0, :], C * common)
    assert_matrix_equal(rows[1, :], D * common)
    return {'unit_pivots': rank, 'trace_parameters': 2, 'center_row_rank_at_most': 1}


def verify_normal_flags():
    q, r = sp.symbols('q r', nonzero=True)
    generators = [word_poly((i,)) for i in range(4)]
    h = p_add(word_poly((0, 1)), word_poly((1, 0)))
    s = p_add(word_poly((2, 3)), word_poly((3, 2)))
    f = p_add(word_poly((1, 0)), p_scale(word_poly((0, 1)), q))
    fbar = p_add(word_poly((1, 0)), p_scale(word_poly((0, 1)), 1 / q))
    g = p_add(word_poly((3, 2)), p_scale(word_poly((2, 3)), r))
    gbar = p_add(word_poly((3, 2)), p_scale(word_poly((2, 3)), 1 / r))
    for generator, scalar in zip(generators, [1 / q, q, 1, 1]):
        assert p_mul(generator, f) == p_scale(p_mul(f, generator), scalar)
    assert p_mul(f, fbar) == p_mul(h, h) == p_mul(fbar, f)
    assert p_mul(g, gbar) == p_mul(s, s) == p_mul(gbar, g)
    for center in (h, s):
        for generator in generators:
            assert p_mul(center, generator) == p_mul(generator, center)

    def quotient_word(word):
        if len(set(word)) != len(word):
            return 0, ()
        coefficient = sp.Integer(1)
        for i, x in enumerate(word):
            for y in word[i + 1:]:
                if x > y:
                    coefficient *= -q if (x, y) == (1, 0) else (
                        -r if (x, y) == (3, 2) else -1)
        return sp.expand(coefficient), tuple(sorted(word))

    def one_step(word, position):
        x, y = word[position:position + 2]
        if x == y:
            return 0, ()
        assert x > y
        scalar = -q if (x, y) == (1, 0) else (-r if (x, y) == (3, 2) else -1)
        result = word[:position] + (y, x) + word[position + 2:]
        coefficient, normal = quotient_word(result)
        return sp.expand(scalar * coefficient), normal

    overlaps = 0
    for word in product(range(4), repeat=3):
        if word[0] >= word[1] >= word[2]:
            assert one_step(word, 0) == one_step(word, 1), word
            overlaps += 1
    assert overlaps == 20
    determinants = []
    for degree in range(5):
        left = list(combinations(range(4), degree))
        right = list(combinations(range(4), 4 - degree))
        pairing = sp.Matrix([[quotient_word(u + v)[0] for v in right] for u in left])
        determinant = sp.factor(pairing.det())
        assert laurent_unit(determinant, (q, r))
        determinants.append(str(determinant))

    hs = p_add(h, p_scale(f, -1))
    ss = p_add(s, p_scale(g, -1))
    assert hs == p_scale(word_poly((0, 1)), 1 - q)
    assert ss == p_scale(word_poly((2, 3)), 1 - r)
    return {'quantum_exterior_overlaps': overlaps,
            'top_pairing_determinants': determinants,
            'hilbert_profile': [1, 4, 6, 4, 1, 0]}


def verify_matrix_model():
    h, s = sp.symbols('h s')
    I2 = sp.eye(2)
    J = sp.diag(1, -1)
    a = sp.kronecker_product(sp.Matrix([[0, h], [0, 0]]), I2)
    b = sp.kronecker_product(sp.Matrix([[0, 0], [1, 0]]), I2)
    c = sp.kronecker_product(J, sp.Matrix([[0, s], [0, 0]]))
    d = sp.kronecker_product(J, sp.Matrix([[0, 0], [1, 0]]))
    mats = [a, b, c, d]
    for mat in mats:
        assert_matrix_equal(mat * mat, sp.zeros(4))
    for i, j in product((0, 1), (2, 3)):
        assert_matrix_equal(mats[i] * mats[j] + mats[j] * mats[i], sp.zeros(4))
    assert_matrix_equal(a * b + b * a, h * sp.eye(4))
    assert_matrix_equal(c * d + d * c, s * sp.eye(4))
    columns = []
    for mask in product((0, 1), repeat=4):
        matrix = sp.eye(4)
        for exponent, generator in zip(mask, mats):
            if exponent:
                matrix = matrix * generator
        columns.append(sp.Matrix(list(matrix)))
    determinant = sp.factor(sp.Matrix.hstack(*columns).det())
    assert clean(determinant / (h ** 8 * s ** 8)) in (1, -1)
    return {'matrix_basis_determinant': str(determinant)}


def verify_general_clifford_cut():
    h, alpha = sp.symbols('h alpha')
    entries = {(i, j): sp.Symbol(f'B{i}{j}') for i in range(4) for j in range(i, 4)}
    B = sp.Matrix(4, 4, lambda i, j: entries[min(i, j), max(i, j)])
    exterior = [tuple(i for i in range(4) if mask & (1 << i)) for mask in range(16)]
    index = {word: i for i, word in enumerate(exterior)}
    operators = []
    for generator in range(4):
        operator = sp.zeros(16)
        for j, word in enumerate(exterior):
            if generator not in word:
                sign = (-1) ** sum(x < generator for x in word)
                operator[index[tuple(sorted((generator,) + word))], j] += sign
            for position, old in enumerate(word):
                shorter = word[:position] + word[position + 1:]
                operator[index[shorter], j] += (-1) ** position * h * B[generator, old]
        operators.append(operator)
    I = sp.eye(16)
    for i, j in combinations(range(4), 2):
        assert_matrix_equal(operators[i] * operators[j] + operators[j] * operators[i],
                            2 * B[i, j] * h * I)
    for i in range(4):
        assert_matrix_equal(operators[i] * operators[i], B[i, i] * h * I)
    omega = operators[0] * operators[1] - B[0, 1] * h * I
    f = omega + alpha * h * I
    fbar = alpha * h * I - omega
    norm = alpha ** 2 + B[0, 0] * B[1, 1] - B[0, 1] ** 2
    assert_matrix_equal(f * fbar, norm * h ** 2 * I)
    assert_matrix_equal(fbar * f, norm * h ** 2 * I)
    vacuum = sp.zeros(16, 1)
    vacuum[0, 0] = 1
    for i in range(4):
        contraction = B[i, 0] * operators[1] - B[i, 1] * operators[0]
        assert_matrix_equal(operators[i] * f - f * operators[i], 2 * h * contraction)
        expected = sp.zeros(16, 1)
        if i >= 2:
            expected[index[(0, 1, i)], 0] = 1
        expected[index[(i,)], 0] += alpha * h
        assert_matrix_equal((operators[i] * f + f * operators[i]) * vacuum / 2, expected)
    top = sp.Matrix([[B[0, 0], B[0, 1] - alpha],
                     [B[0, 1] + alpha, B[1, 1]]])
    assert clean(top.det() - norm) == 0
    assert norm.subs({B[0, 0]: 0, B[0, 1]: 0}) == alpha ** 2
    # A rank-four bivector gives invertible wedge and contraction factors.
    W = sp.zeros(4)
    triples = list(combinations(range(4), 3))
    for j in range(4):
        for pair in ((0, 1), (2, 3)):
            word = pair + (j,)
            if len(set(word)) == 3:
                sign = (-1) ** sum(x > y for i, x in enumerate(word) for y in word[i + 1:])
                W[triples.index(tuple(sorted(word))), j] += sign
    assert W.det() in (1, -1)
    contraction_factor = sp.diag(sp.Matrix([[0, -1], [1, 0]]),
                                 sp.Matrix([[0, -1], [1, 0]]))
    assert contraction_factor.det() == 1
    return {'general_norm': str(norm), 'top_pairing_determinant': str(sp.factor(top.det())),
            'rank_four_wedge_determinant': int(W.det())}


def main():
    started = perf_counter()
    assert [len(square_basis(n)) for n in range(5)] == [1, 4, 8, 12, 16]
    checks = {
        'diagonal_diagonal': verify_diagonal_trace(),
        'reflection_diagonal': verify_reflection_diagonal_trace(),
        'reflection_reflection': verify_two_reflections_trace(),
        'normal_flags': verify_normal_flags(),
        'matrix_model': verify_matrix_model(),
        'general_clifford_cut': verify_general_clifford_cut(),
    }
    print(json.dumps({'status': 'PASS', 'seconds': round(perf_counter() - started, 3),
                      'arithmetic': 'exact symbolic rational/Laurent polynomials',
                      'checks': checks}, indent=2, ensure_ascii=False))


if __name__ == '__main__':
    main()
