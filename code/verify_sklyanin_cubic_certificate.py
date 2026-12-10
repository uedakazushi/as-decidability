#!/usr/bin/env python3
"""Exact finite certificate for the central cubic of S(1,2,3), v0.7.

Relations: yz+2zy+3x^2, zx+2xz+3y^2, xy+2yx+3z^2.
All arithmetic is rational, using only the Python standard library.
Finite word spaces through degree four are quotiented by the complete
degree-wise relation spaces; no finite noncommutative Groebner basis is
assumed.  The literature normalization of the cubic is
    g=57*y^3+52*y*x*z-19*x*y*z-78*x^3.
Its centrality and its spanning the degree-three center are checked in
degree four.

The right Koszul complex is K_r=E_r^* tensor A, where E=A!.  Its differential
is the transpose of right multiplication in E.  We construct h1,h2 with
quadratic and cubic entries, respectively, and check all coefficients of
    D(z)^2=g*z*I_8,       D(z)=d+h1*z+h2*z^2.
The even/odd blocks of D(1) give a 4 by 4 matrix factorization of g.

The accompanying mathematical proof independently supplies the Koszul
exactness and the domain/regularity assertion.  Finite rank checks and a
curvature identity alone do not prove these global properties.
"""

import argparse
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import gcd, lcm
import hashlib
import json
from pathlib import Path


N = 3
DIMENSIONS = (1, 3, 3, 1)
OFFSETS = (0, 1, 4, 7)
RELATIONS = (
    {(1, 2): 1, (2, 1): 2, (0, 0): 3},
    {(2, 0): 1, (0, 2): 2, (1, 1): 3},
    {(0, 1): 1, (1, 0): 2, (2, 2): 3},
)
CENTRAL_CUBIC = {(1, 1, 1): 57, (1, 0, 2): 52,
                 (0, 1, 2): -19, (0, 0, 0): -78}


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def add_entry(target, key, value):
    if value:
        target[key] = target.get(key, 0) + value
        if not target[key]:
            del target[key]


def echelon(rows):
    pivots = {}
    for original in rows:
        row = {j: Fraction(v) for j, v in original.items() if v}
        while row:
            pivot = min(row)
            coefficient = row[pivot]
            if pivot not in pivots:
                pivots[pivot] = {j: v / coefficient for j, v in row.items()}
                break
            for j, value in pivots[pivot].items():
                add_entry(row, j, -coefficient * value)
    return pivots


def nullspace(rows, columns):
    pivots = echelon(rows)
    free = [j for j in range(columns) if j not in pivots]
    result = []
    for j in free:
        vector = [Fraction(0)] * columns
        vector[j] = Fraction(1)
        for pivot, row in sorted(pivots.items(), reverse=True):
            vector[pivot] = -sum(value * vector[k] for k, value in row.items()
                                 if k != pivot)
        result.append(vector)
    return result, len(pivots)


def solve(equations, constants, unknown_count):
    pivots = {}
    keys = sorted(set(equations) | set(constants))
    for key in keys:
        row = {j: Fraction(v) for j, v in equations.get(key, {}).items() if v}
        rhs = Fraction(constants.get(key, 0))
        while row:
            pivot = min(row)
            coefficient = row[pivot]
            if pivot not in pivots:
                pivots[pivot] = ({j: v / coefficient for j, v in row.items()},
                                 rhs / coefficient)
                break
            known, known_rhs = pivots[pivot]
            for j, value in known.items():
                add_entry(row, j, -coefficient * value)
            rhs -= coefficient * known_rhs
        else:
            require(not rhs, f"Inconsistent finite equation at {key}")
    vector = [Fraction(0)] * unknown_count
    for pivot, (row, rhs) in sorted(pivots.items(), reverse=True):
        vector[pivot] = rhs - sum(value * vector[j] for j, value in row.items()
                                  if j != pivot)
    return vector, {"unknowns": unknown_count, "equations": len(keys),
                    "rank": len(pivots), "free_variables": unknown_count - len(pivots)}


class WordQuotient:
    """Complete finite degree quotients of a homogeneous quadratic presentation."""

    def __init__(self, relations, max_degree=4):
        self.words = []
        self.indices = []
        self.pivots = []
        self.bases = []
        for degree in range(max_degree + 1):
            words = list(product(range(N), repeat=degree))
            indices = {word: i for i, word in enumerate(words)}
            rows = []
            for left_length in range(degree - 1):
                right_length = degree - 2 - left_length
                for left in product(range(N), repeat=left_length):
                    for right in product(range(N), repeat=right_length):
                        for relation in relations:
                            rows.append({indices[left + word + right]: coefficient
                                         for word, coefficient in relation.items()})
            pivots = echelon(rows)
            self.words.append(words)
            self.indices.append(indices)
            self.pivots.append(pivots)
            self.bases.append([word for j, word in enumerate(words) if j not in pivots])

    @lru_cache(maxsize=None)
    def reduce_word(self, word):
        degree = len(word)
        require(degree < len(self.words), "Requested a degree beyond the finite computation")
        row = {self.indices[degree][word]: Fraction(1)}
        for pivot, relation in sorted(self.pivots[degree].items()):
            coefficient = row.get(pivot, 0)
            if coefficient:
                for j, value in relation.items():
                    add_entry(row, j, -coefficient * value)
        return tuple((self.words[degree][j], coefficient)
                     for j, coefficient in sorted(row.items()))

    def multiply(self, left, right):
        result = {}
        for u, a in left.items():
            for v, b in right.items():
                for word, coefficient in self.reduce_word(u + v):
                    add_entry(result, word, a * b * coefficient)
        return result

    def reduce(self, expression):
        result = {}
        for word, coefficient in expression.items():
            for normal, value in self.reduce_word(word):
                add_entry(result, normal, coefficient * value)
        return result


def add(*expressions):
    result = {}
    for expression in expressions:
        for word, coefficient in expression.items():
            add_entry(result, word, coefficient)
    return result


def scale(expression, scalar):
    return {word: scalar * value for word, value in expression.items() if scalar * value}


def matrix_accumulate(target, position, expression):
    result = add(target.get(position, {}), expression)
    if result:
        target[position] = result
    else:
        target.pop(position, None)


def matrix_add(*matrices):
    result = {}
    for matrix in matrices:
        for position, expression in matrix.items():
            matrix_accumulate(result, position, expression)
    return result


def matrix_scale(matrix, scalar):
    return {position: scale(expression, scalar) for position, expression in matrix.items()}


def matrix_multiply(algebra, left, right):
    right_rows = {}
    for (row, column), expression in right.items():
        right_rows.setdefault(row, []).append((column, expression))
    result = {}
    for (row, middle), a in left.items():
        for column, b in right_rows.get(middle, ()):
            matrix_accumulate(result, (row, column), algebra.multiply(a, b))
    return result


def anticommutator(algebra, left, right):
    return matrix_add(matrix_multiply(algebra, left, right),
                      matrix_multiply(algebra, right, left))


def identity(expression, size=8):
    return {(i, i): dict(expression) for i in range(size)}


def quadratic_dual_relations():
    words = list(product(range(N), repeat=2))
    index = {word: i for i, word in enumerate(words)}
    rows = [{index[word]: coefficient for word, coefficient in relation.items()}
            for relation in RELATIONS]
    vectors, rank = nullspace(rows, len(words))
    require(rank == 3 and len(vectors) == 6, "Quadratic relation ranks changed")
    return [{word: coefficient for word, coefficient in zip(words, vector) if coefficient}
            for vector in vectors]


def central_cubic(algebra):
    equations = {}
    for j, word in enumerate(algebra.bases[3]):
        for i in range(N):
            generator = {(i,): Fraction(1)}
            commutator = add(algebra.multiply({word: 1}, generator),
                             scale(algebra.multiply(generator, {word: 1}), -1))
            for target, coefficient in commutator.items():
                add_entry(equations.setdefault((i, target), {}), j, coefficient)
    vectors, rank = nullspace([equations[k] for k in sorted(equations)],
                              len(algebra.bases[3]))
    require(len(vectors) == 1, "Degree-three center is not one dimensional")
    vector = vectors[0]
    denominator = lcm(*(v.denominator for v in vector))
    integers = [int(v * denominator) for v in vector]
    common = gcd(*integers)
    integers = [v // common for v in integers]
    if next(v for v in integers if v) < 0:
        integers = [-v for v in integers]
    kernel_generator = {word: Fraction(coefficient)
                        for word, coefficient in zip(algebra.bases[3], integers) if coefficient}
    g = algebra.reduce(CENTRAL_CUBIC)
    require(g == scale(kernel_generator, -1), "Literature cubic does not span the computed center")
    for i in range(N):
        require(algebra.multiply(g, {(i,): 1}) == algebra.multiply({(i,): 1}, g),
                "Computed cubic is not central")
    return g, {"unknowns": len(vector), "equations": len(equations), "rank": rank,
               "dimension": len(vectors)}


def koszul_matrix(algebra, dual):
    result = {}
    for degree in range(1, 4):
        for row, word in enumerate(dual.bases[degree - 1]):
            for i in range(N):
                values = dict(dual.reduce_word(word + (i,)))
                for column, target in enumerate(dual.bases[degree]):
                    coefficient = values.get(target, 0)
                    if coefficient:
                        position = (OFFSETS[degree - 1] + row, OFFSETS[degree] + column)
                        matrix_accumulate(result, position, {(i,): coefficient})
    require(not matrix_multiply(algebra, result, result), "The right Koszul differential fails d^2=0")
    return result


def solve_homotopy(algebra, differential, shift, coefficient_degree, target):
    variables = []
    for degree in range(4 - shift):
        for row in range(DIMENSIONS[degree + shift]):
            for column in range(DIMENSIONS[degree]):
                for word in algebra.bases[coefficient_degree]:
                    variables.append((OFFSETS[degree + shift] + row,
                                      OFFSETS[degree] + column, word))
    rows, columns = {}, {}
    for (row, column), expression in differential.items():
        rows.setdefault(row, []).append((column, expression))
        columns.setdefault(column, []).append((row, expression))
    equations = {}

    def contribute(position, expression, variable):
        for word, coefficient in expression.items():
            add_entry(equations.setdefault(position + (word,), {}), variable, coefficient)

    for variable, (row, column, word) in enumerate(variables):
        for new_row, value in columns.get(row, ()):
            contribute((new_row, column), algebra.multiply(value, {word: 1}), variable)
        for new_column, value in rows.get(column, ()):
            contribute((row, new_column), algebra.multiply({word: 1}, value), variable)
    constants = {position + (word,): coefficient
                 for position, expression in target.items() for word, coefficient in expression.items()}
    solution, report = solve(equations, constants, len(variables))
    result = {}
    for value, (row, column, word) in zip(solution, variables):
        if value:
            matrix_accumulate(result, (row, column), {word: value})
    require(anticommutator(algebra, differential, result) == target,
            "Homotopy failed independent substitution")
    report["nonzero_matrix_entries"] = len(result)
    report["nonzero_scalar_coefficients"] = sum(bool(v) for v in solution)
    return result, report


def serialize_expression(expression):
    return [{"word": list(word), "coefficient": [Fraction(value).numerator,
                                                  Fraction(value).denominator]}
            for word, value in sorted(expression.items())]


def serialize_matrix(matrix):
    return [{"row": row, "column": column, "terms": serialize_expression(expression)}
            for (row, column), expression in sorted(matrix.items())]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--certificate-json", type=Path)
    args = parser.parse_args()
    algebra = WordQuotient(RELATIONS)
    require([len(b) for b in algebra.bases] == [1, 3, 6, 10, 15], "Unexpected finite Hilbert data of A")
    dual = WordQuotient(quadratic_dual_relations())
    require([len(b) for b in dual.bases] == [1, 3, 3, 1, 0], "Unexpected quadratic dual")
    pairings = []
    for degree in range(4):
        rows = []
        for left in dual.bases[degree]:
            row = {}
            for j, right in enumerate(dual.bases[3 - degree]):
                value = dict(dual.reduce_word(left + right)).get(dual.bases[3][0], 0)
                if value:
                    row[j] = value
            rows.append(row)
        pairings.append(len(echelon(rows)))
    require(pairings == list(DIMENSIONS), "Dual Frobenius pairing fails")
    g, center_report = central_cubic(algebra)
    d = koszul_matrix(algebra, dual)
    h1, first = solve_homotopy(algebra, d, 1, 2, identity(g))
    square = matrix_multiply(algebra, h1, h1)
    h2, second = solve_homotopy(algebra, d, 3, 3, matrix_scale(square, -1))
    require(not anticommutator(algebra, h1, h2), "Mixed higher homotopy failed")
    require(not matrix_multiply(algebra, h2, h2), "Top higher homotopy failed")
    # Unlike the Clifford-square example, the chosen second correction survives
    # in B=A/(g), and d+h1*z alone is not a differential on B.
    require(len(echelon([g, h2[(7, 0)]])) == 2,
            "The chosen h2 unexpectedly vanishes modulo g")
    multiples = echelon([algebra.multiply(g, {(i,): 1}) for i in range(N)])
    surviving_square_entries = 0
    for expression in square.values():
        remainder = dict(expression)
        for pivot, row in sorted(multiples.items()):
            coefficient = remainder.get(pivot, 0)
            for word, value in row.items():
                add_entry(remainder, word, -coefficient * value)
        surviving_square_entries += bool(remainder)
    require(surviving_square_entries == 6, "Unexpected h1-square reduction modulo g")
    curved = (d, h1, h2)
    for power in range(5):
        coefficient = matrix_add(*(matrix_multiply(algebra, curved[i], curved[j])
                                   for i in range(3) for j in range(3) if i + j == power))
        require(coefficient == (identity(g) if power == 1 else {}),
                f"Curvature identity failed at z^{power}")
    for matrix, degree in zip(curved, (1, 2, 3)):
        require(all(len(word) == degree for expression in matrix.values() for word in expression),
                "A differential entry has the wrong internal degree")
    even = [0, 4, 5, 6]
    odd = [1, 2, 3, 7]
    ei, oi = {x: j for j, x in enumerate(even)}, {x: j for j, x in enumerate(odd)}
    p, q = {}, {}
    for (row, column), expression in matrix_add(*curved).items():
        if row in oi and column in ei:
            p[oi[row], ei[column]] = expression
        else:
            require(row in ei and column in oi, "Parity was not reversed")
            q[ei[row], oi[column]] = expression
    require(matrix_multiply(algebra, p, q) == identity(g, 4)
            and matrix_multiply(algebra, q, p) == identity(g, 4),
            "The periodic matrices do not factor g")
    certificate = {"schema": "sklyanin-123-central-cubic-v1", "field": "Q",
        "letters": ["x", "y", "z"],
        "relations": [serialize_expression(r) for r in RELATIONS],
        "A_bases_degrees_0_to_4": algebra.bases,
        "E_bases_degrees_0_to_3": dual.bases[:4],
        "convention": "Right Koszul complex, row target and column source; matrix products in displayed order",
        "central_cubic": serialize_expression(g),
        "central_cubic_input": serialize_expression(CENTRAL_CUBIC),
        "even_indices": even, "odd_indices": odd,
        "matrices": {name: serialize_matrix(matrix) for name, matrix in
                     (("d", d), ("h1", h1), ("h2", h2), ("P", p), ("Q", q))}}
    encoded = json.dumps(certificate, sort_keys=True, separators=(",", ":")).encode()
    report = {"status": "PASS", "certificate": certificate["schema"], "field": "Q",
        "A_finite_Hilbert_function": [len(b) for b in algebra.bases],
        "E_finite_Hilbert_function": [len(b) for b in dual.bases],
        "E_Frobenius_pairing_ranks": pairings,
        "center_cubic": center_report, "g_input": serialize_expression(CENTRAL_CUBIC),
        "g_normal_form": serialize_expression(g),
        "h1": first, "h2": second,
        "curved_matrix": {"size": 8, "nonzero_entries_by_z_degree": [len(m) for m in curved],
                          "entry_degrees_by_z_degree": [1, 2, 3]},
        "matrix_factorization": {"size": 4, "P_nonzero_entries": len(p), "Q_nonzero_entries": len(q)},
        "chosen_higher_correction": {"h2_nonzero_mod_g": True,
            "h1_squared_nonzero_entries_mod_g": surviving_square_entries},
        "identities": {"d^2=0": True, "dh1+h1d=gI": True,
                       "h1^2+dh2+h2d=0": True, "h1h2+h2h1=0": True,
                       "h2^2=0": True, "D(z)^2=gzI8": True, "PQ=QP=gI4": True},
        "certificate_sha256": hashlib.sha256(encoded).hexdigest(),
        "scope": "Finite exact identities. Global Koszul exactness, central regularity, and K2 use the accompanying proof."}
    if args.certificate_json:
        args.certificate_json.parent.mkdir(parents=True, exist_ok=True)
        args.certificate_json.write_text(json.dumps(certificate, indent=2) + "\n")
        report["exported_certificate"] = str(args.certificate_json)
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
