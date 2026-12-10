#!/usr/bin/env python3
"""Exact finite data for the cyclic Clifford quartic (2026-12-10, v0.6).

Only the Python standard library is used.  All linear algebra is over Q.
The commutative quadratic dual is
    E = Q[y1,y2,y3,y4] /
        (y1^2-y2*y3, y2^2-y3*y4, y3^2-y4*y1, y4^2-2*y1*y2).
The Clifford model is free on increasing squarefree words over Q[s1,...,s4],
with xi^2=si and anticommutators
    {x1,x2}=-2*s4, {x1,x3}=0, {x1,x4}=-s3,
    {x2,x3}=-s1,   {x2,x4}=0, {x3,x4}=-s2.

In the right Koszul complex C_n=E_n^* tensor A, columns are source basis
vectors and matrices act on their right coefficients by left multiplication.
The transposes of multiplication by yi give d.  We solve, with free
variables set to zero, for linear-entry maps a:C_n->C_(n+1) and
b:C_n->C_(n+3), and verify
    d^2=0, da+ad=s1*I, a^2+db+bd=0, ab+ba=0, b^2=0.
Consequently h1=s1*a, h2=s1^2*b give the actual finite curved matrix
    D(z)=d+h1*z+h2*z^2,       D(z)^2=s1^2*z*I.
Here z is central and encodes lowering a divided-power level.

The program verifies E through degree five, its Frobenius pairings, all
twenty Clifford overlaps, and the complete polynomial matrix identities.
Exactness and K2 generation require the accompanying mathematical proof;
a square-zero or curved matrix identity alone is not an exactness proof.
--certificate-json PATH exports the deterministically regenerated matrices.
"""

import argparse
from fractions import Fraction
from functools import lru_cache
import hashlib
from itertools import combinations_with_replacement
import json
from pathlib import Path


ZERO = (0, 0, 0, 0)
UNITS = tuple(tuple(int(i == j) for j in range(4)) for i in range(4))
DIMENSIONS = (1, 4, 6, 4, 1)
OFFSETS = (0, 1, 5, 11, 15)
ANTICOMMUTATORS = {
    (0, 1): (-2, 3), (0, 2): (0, 0), (0, 3): (-1, 2),
    (1, 2): (-1, 0), (1, 3): (0, 0), (2, 3): (-1, 1),
}


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def add_exponents(left, right):
    return tuple(a + b for a, b in zip(left, right))


def accumulate(target, key, value):
    if value:
        target[key] = target.get(key, 0) + value
        if not target[key]:
            del target[key]


def combinations(total, length=4):
    """Exponent vectors in descending lexicographic order."""
    if length == 1:
        yield (total,)
        return
    for first in range(total, -1, -1):
        for rest in combinations(total - first, length - 1):
            yield (first,) + rest


def echelon(rows):
    """Sparse rational echelon basis; pivot rows have leading coefficient one."""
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
                accumulate(row, j, -coefficient * value)
    return pivots


class CommutativeDual:
    def __init__(self):
        self.monomials = []
        self.indices = []
        self.pivots = []
        self.bases = []
        self.free_columns = []
        quadrics = [
            {(2, 0, 0, 0): 1, (0, 1, 1, 0): -1},
            {(0, 2, 0, 0): 1, (0, 0, 1, 1): -1},
            {(0, 0, 2, 0): 1, (1, 0, 0, 1): -1},
            {(0, 0, 0, 2): 1, (1, 1, 0, 0): -2},
        ]
        for degree in range(6):
            all_monomials = list(combinations(degree))
            standard = [m for m in all_monomials if max(m) <= 1]
            ordered = [m for m in all_monomials if max(m) > 1] + standard
            indices = {m: j for j, m in enumerate(ordered)}
            rows = []
            if degree >= 2:
                for q in quadrics:
                    for multiplier in combinations(degree - 2):
                        rows.append({indices[add_exponents(m, multiplier)]: c
                                     for m, c in q.items()})
            pivots = echelon(rows)
            free = [j for j in range(len(ordered)) if j not in pivots]
            require([ordered[j] for j in free] == standard,
                    f"Squarefree basis failed in degree {degree}")
            self.monomials.append(ordered)
            self.indices.append(indices)
            self.pivots.append(pivots)
            self.bases.append(standard)
            self.free_columns.append(free)
        require([len(b) for b in self.bases] == [1, 4, 6, 4, 1, 0],
                "Unexpected Hilbert function of E")

    @lru_cache(maxsize=None)
    def reduce(self, monomial):
        degree = sum(monomial)
        require(degree <= 5, "Only reductions through degree five are stored")
        row = {self.indices[degree][monomial]: Fraction(1)}
        for pivot, relation in sorted(self.pivots[degree].items()):
            coefficient = row.get(pivot, 0)
            if coefficient:
                for j, value in relation.items():
                    accumulate(row, j, -coefficient * value)
        return tuple(row.get(j, Fraction(0)) for j in self.free_columns[degree])

    def pairing_ranks(self):
        ranks = []
        for degree in range(5):
            rows = []
            for left in self.bases[degree]:
                rows.append({j: self.reduce(add_exponents(left, right))[0]
                             for j, right in enumerate(self.bases[4 - degree])})
            ranks.append(len(echelon(rows)))
        require(ranks == list(DIMENSIONS), "Frobenius pairing failed")
        return ranks


# An algebra element is a sparse dictionary ((s-exponents), squarefree mask)
# -> rational coefficient.  The mask means the increasing ordered x-word.
def algebra_add(*elements):
    result = {}
    for element in elements:
        for monomial, coefficient in element.items():
            accumulate(result, monomial, coefficient)
    return result


def algebra_scale(element, coefficient, exponent=ZERO):
    return {(add_exponents(s, exponent), mask): coefficient * value
            for (s, mask), value in element.items() if coefficient * value}


def word_of_mask(mask):
    return tuple(i for i in range(4) if mask & (1 << i))


def one_step(word, position):
    left, right = word[position:position + 2]
    require(left >= right, "Chosen adjacent pair is already normal")
    removed = word[:position] + word[position + 2:]
    if left == right:
        return [(1, UNITS[left], removed)]
    swapped = word[:position] + (right, left) + word[position + 2:]
    coefficient, central = ANTICOMMUTATORS[(right, left)]
    terms = [(-1, ZERO, swapped)]
    if coefficient:
        terms.append((coefficient, UNITS[central], removed))
    return terms


def finish_step(word, position):
    result = {}
    for coefficient, exponent, remainder in one_step(word, position):
        for monomial, value in algebra_scale(normal_word(remainder),
                                             coefficient, exponent).items():
            accumulate(result, monomial, value)
    return result


@lru_cache(maxsize=None)
def normal_word(word):
    for position in range(len(word) - 1):
        if word[position] >= word[position + 1]:
            return finish_step(word, position)
    return {(ZERO, sum(1 << i for i in word)): Fraction(1)}


@lru_cache(maxsize=None)
def multiply_masks(left, right):
    return normal_word(word_of_mask(left) + word_of_mask(right))


def algebra_multiply(left, right):
    result = {}
    for (s, left_mask), a in left.items():
        for (t, right_mask), b in right.items():
            for (u, mask), c in multiply_masks(left_mask, right_mask).items():
                accumulate(result, (add_exponents(add_exponents(s, t), u), mask),
                           a * b * c)
    return result


GENERATORS = tuple({(ZERO, 1 << i): Fraction(1)} for i in range(4))


def check_clifford_overlaps():
    triples = list(combinations_with_replacement(range(4), 3))
    for increasing in triples:
        word = tuple(reversed(increasing))
        require(finish_step(word, 0) == finish_step(word, 1),
                f"Unresolved Clifford overlap: {word}")
    require(len(triples) == 20, "Unexpected number of overlaps")
    return len(triples)


def matrix_accumulate(target, position, element):
    new = algebra_add(target.get(position, {}), element)
    if new:
        target[position] = new
    else:
        target.pop(position, None)


def matrix_add(*matrices):
    result = {}
    for matrix in matrices:
        for position, element in matrix.items():
            matrix_accumulate(result, position, element)
    return result


def matrix_scale(matrix, coefficient, exponent=ZERO):
    return {position: algebra_scale(element, coefficient, exponent)
            for position, element in matrix.items() if coefficient}


def matrix_multiply(left, right):
    right_rows = {}
    for (row, column), element in right.items():
        right_rows.setdefault(row, []).append((column, element))
    result = {}
    for (row, middle), a in left.items():
        for column, b in right_rows.get(middle, ()):
            matrix_accumulate(result, (row, column), algebra_multiply(a, b))
    return result


def anticommutator(left, right):
    return matrix_add(matrix_multiply(left, right), matrix_multiply(right, left))


def identity(exponent=ZERO, size=16):
    return {(i, i): {(exponent, 0): Fraction(1)} for i in range(size)}


def koszul_matrix(dual):
    result = {}
    for degree in range(1, 5):
        for source_index, monomial in enumerate(dual.bases[degree - 1]):
            for generator in range(4):
                product = dual.reduce(add_exponents(monomial, UNITS[generator]))
                for target_index, coefficient in enumerate(product):
                    if coefficient:
                        # Transpose the multiplication E_(n-1) -> E_n.
                        position = (OFFSETS[degree - 1] + source_index,
                                    OFFSETS[degree] + target_index)
                        matrix_accumulate(result, position,
                                          algebra_scale(GENERATORS[generator],
                                                        coefficient))
    require(not matrix_multiply(result, result), "Koszul differential does not square to zero")
    return result


def solve_sparse(equations, constants, unknown_count):
    """Deterministic elimination, followed by zero free variables and back substitution."""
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
                accumulate(row, j, -coefficient * value)
            rhs -= coefficient * known_rhs
        else:
            require(not rhs, f"Inconsistent homotopy equation at {key}")
    solution = [Fraction(0) for _ in range(unknown_count)]
    for pivot, (row, rhs) in sorted(pivots.items(), reverse=True):
        solution[pivot] = rhs - sum(v * solution[j] for j, v in row.items()
                                    if j != pivot)
    return solution, {"unknowns": unknown_count, "equations": len(keys),
                      "rank": len(pivots), "free_variables": unknown_count - len(pivots)}


def solve_homotopy(differential, shift, target):
    """Solve d*h+h*d=target for h of the requested homological shift and linear entries."""
    variables = []
    for degree in range(5 - shift):
        for row in range(DIMENSIONS[degree + shift]):
            for column in range(DIMENSIONS[degree]):
                for generator in range(4):
                    variables.append((OFFSETS[degree + shift] + row,
                                      OFFSETS[degree] + column, generator))
    rows, columns = {}, {}
    for (row, column), element in differential.items():
        rows.setdefault(row, []).append((column, element))
        columns.setdefault(column, []).append((row, element))
    equations = {}

    def contribution(position, element, variable):
        for (exponent, mask), coefficient in element.items():
            key = position + (exponent, mask)
            accumulate(equations.setdefault(key, {}), variable, coefficient)

    for variable, (row, column, generator) in enumerate(variables):
        for new_row, value in columns.get(row, ()):
            contribution((new_row, column),
                         algebra_multiply(value, GENERATORS[generator]), variable)
        for new_column, value in rows.get(column, ()):
            contribution((row, new_column),
                         algebra_multiply(GENERATORS[generator], value), variable)
    constants = {position + (exponent, mask): coefficient
                 for position, element in target.items()
                 for (exponent, mask), coefficient in element.items()}
    solution, report = solve_sparse(equations, constants, len(variables))
    result = {}
    for coefficient, (row, column, generator) in zip(solution, variables):
        if coefficient:
            matrix_accumulate(result, (row, column),
                              algebra_scale(GENERATORS[generator], coefficient))
    require(anticommutator(differential, result) == target,
            "Solved homotopy fails independent matrix substitution")
    report["nonzero_matrix_entries"] = len(result)
    report["nonzero_scalar_coefficients"] = sum(bool(v) for v in solution)
    return result, report


def serialize_matrix(matrix):
    result = []
    for (row, column), element in sorted(matrix.items()):
        terms = []
        for (exponent, mask), coefficient in sorted(element.items()):
            coefficient = Fraction(coefficient)
            terms.append({"s_exponents": list(exponent), "x_mask": mask,
                          "coefficient": [coefficient.numerator, coefficient.denominator]})
        result.append({"row": row, "column": column, "terms": terms})
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--certificate-json", type=Path,
                        help="export E bases and the exact d,a,b,h1,h2 matrices")
    args = parser.parse_args()
    dual = CommutativeDual()
    pairing_ranks = dual.pairing_ranks()
    overlap_count = check_clifford_overlaps()
    d = koszul_matrix(dual)
    a, a_report = solve_homotopy(d, 1, identity(UNITS[0]))
    a_squared = matrix_multiply(a, a)
    b, b_report = solve_homotopy(d, 3, matrix_scale(a_squared, -1))
    require(not anticommutator(a, b), "The mixed higher homotopy does not vanish")
    require(not matrix_multiply(b, b), "The highest homotopy does not square to zero")
    s1_squared = add_exponents(UNITS[0], UNITS[0])
    h1 = matrix_scale(a, 1, UNITS[0])
    h2 = matrix_scale(b, 1, s1_squared)
    curved = (d, h1, h2)
    for power in range(5):
        coefficient = matrix_add(*(matrix_multiply(curved[i], curved[j])
                                   for i in range(3) for j in range(3)
                                   if i + j == power))
        expected = identity(s1_squared) if power == 1 else {}
        require(coefficient == expected,
                f"Curved matrix identity failed at z^{power}")
    for matrix, degree in zip(curved, (1, 3, 5)):
        require(all(2 * sum(exponent) + mask.bit_count() == degree
                    for element in matrix.values() for exponent, mask in element),
                "A curved-matrix entry has the wrong internal degree")
    even = [OFFSETS[n] + j for n in (0, 2, 4) for j in range(DIMENSIONS[n])]
    odd = [OFFSETS[n] + j for n in (1, 3) for j in range(DIMENSIONS[n])]
    even_index, odd_index = ({v: j for j, v in enumerate(part)}
                            for part in (even, odd))
    tail_p, tail_q = {}, {}
    for (row, column), element in matrix_add(*curved).items():
        if row in odd_index and column in even_index:
            tail_p[odd_index[row], even_index[column]] = element
        else:
            require(row in even_index and column in odd_index,
                    "The curved matrix does not reverse parity")
            tail_q[even_index[row], odd_index[column]] = element
    require(matrix_multiply(tail_p, tail_q) == identity(s1_squared, 8)
            and matrix_multiply(tail_q, tail_p) == identity(s1_squared, 8),
            "The two tail matrices do not factor the quartic")
    require(a_report["unknowns"] == 224 and b_report["unknowns"] == 32,
            "Unexpected homotopy dimensions")
    certificate = {
        "schema": "cyclic-clifford-quartic-v1", "field": "Q",
        "basis_convention": "E squarefree monomials in descending exponent lex order; degree blocks 0..4",
        "E_bases": dual.bases[:5],
        "Clifford_basis": "x_mask uses bits 0..3 for x1..x4 in increasing word order",
        "matrix_convention": "row target, column source; products in the displayed order",
        "D_z_coefficients": ["d", "h1", "h2"],
        "tail_even_basis_indices": even, "tail_odd_basis_indices": odd,
        "matrices": {name: serialize_matrix(matrix)
                     for name, matrix in (("d", d), ("a", a), ("b", b),
                                           ("h1", h1), ("h2", h2),
                                           ("tail_P", tail_p), ("tail_Q", tail_q))},
    }
    encoded = json.dumps(certificate, sort_keys=True, separators=(",", ":")).encode()
    report = {
        "certificate": certificate["schema"], "field": "Q",
        "E": {"Hilbert_function_degrees_0_to_5": [len(basis) for basis in dual.bases],
              "relation_ranks_degrees_0_to_5": [len(p) for p in dual.pivots],
              "squarefree_basis": True, "Frobenius_pairing_ranks": pairing_ranks},
        "Clifford": {"central_module_rank": 16, "resolved_overlaps": overlap_count},
        "a": a_report, "b": b_report,
        "identities": {"d^2=0": True, "da+ad=s1*I": True,
                       "a^2+db+bd=0": True, "ab+ba=0": True, "b^2=0": True,
                       "D(z)^2=s1^2*z*I": True, "PQ=QP=s1^2*I_8": True,
                       "all_differential_entries_have_positive_degree": True},
        "curved_matrix": {"size": [16, 16], "z_degree": 2,
                          "nonzero_entries_by_z_degree": [len(m) for m in curved],
                          "entry_degrees_by_z_degree": [1, 3, 5]},
        "periodic_tail": {"rank_each_parity": 8,
                          "P_nonzero_entries": len(tail_p),
                          "Q_nonzero_entries": len(tail_q)},
        "certificate_sha256": hashlib.sha256(encoded).hexdigest(),
        "scope": "Exact finite identities; exactness and K2 generation use the accompanying mathematical proof.",
    }
    if args.certificate_json:
        args.certificate_json.parent.mkdir(parents=True, exist_ok=True)
        args.certificate_json.write_text(json.dumps(certificate, indent=2) + "\n", encoding="utf-8")
        report["exported_certificate"] = str(args.certificate_json)
    print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
