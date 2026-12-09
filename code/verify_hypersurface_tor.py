#!/usr/bin/env python3
"""Exact low-degree Tor of Fermat cubic/quartic coordinate rings.

Independent reduced-bar computation over Q for B=Q[x_1,...,x_d]/sum x_i^m.
This checks the stated finite Betti strands, not all-degree K2 generation.
"""
from functools import lru_cache
from itertools import product
from math import comb
import json

from verify_finite_model import rank


class FermatQuotient:
    def __init__(self, variables, relation_degree):
        self.variables = variables
        self.relation_degree = relation_degree

    @lru_cache(None)
    def basis(self, degree):
        return tuple(prefix + (degree - sum(prefix),)
                     for prefix in product(range(degree + 1), repeat=self.variables - 1)
                     if 0 <= degree - sum(prefix) < self.relation_degree)

    @lru_cache(None)
    def multiply(self, left, right):
        total = tuple(a + b for a, b in zip(left, right))
        if total[-1] < self.relation_degree:
            return ((total, 1),)
        result = []
        for i in range(self.variables - 1):
            reduced = list(total)
            reduced[-1] -= self.relation_degree
            reduced[i] += self.relation_degree
            result.append((tuple(reduced), -1))
        return tuple(result)

    @lru_cache(None)
    def bar_basis(self, homological, internal):
        if homological == 0:
            return ((),) if internal == 0 else ()
        return tuple((word,) + suffix
                     for degree in range(1, internal - homological + 2)
                     for word in self.basis(degree)
                     for suffix in self.bar_basis(homological - 1, internal - degree))

    def differential(self, homological, internal):
        target = {word: i for i, word in enumerate(self.bar_basis(homological - 1, internal))}
        columns = []
        for word in self.bar_basis(homological, internal):
            column = {}
            for i in range(homological - 1):
                for merged, coefficient in self.multiply(word[i], word[i + 1]):
                    row = target[word[:i] + (merged,) + word[i + 2:]]
                    column[row] = column.get(row, 0) + (-1) ** i * coefficient
            columns.append({row: value for row, value in column.items() if value})
        return columns


def expected_betti(d, m, homological, internal):
    return sum(comb(d, i) for i in range(d + 1)
               for periodic in range(internal // m + 1)
               if i + 2 * periodic == homological and i + m * periodic == internal)


def check(d, m, bound):
    algebra = FermatQuotient(d, m)
    betti = []
    for internal in range(1, bound + 1):
        differentials = {p: algebra.differential(p, internal)
                         for p in range(1, internal + 1)}
        ranks = {0: 0, internal + 1: 0}
        for p, columns in differentials.items():
            ranks[p] = rank(columns)
        for p in range(2, internal + 1):
            for column in differentials[p]:
                square = {}
                for intermediate, coefficient in column.items():
                    for target, value in differentials[p - 1][intermediate].items():
                        square[target] = square.get(target, 0) + coefficient * value
                assert not any(square.values()), "bar differential must square to zero"
        for p in range(1, internal + 1):
            dimension = len(algebra.bar_basis(p, internal)) - ranks[p] - ranks[p + 1]
            assert dimension == expected_betti(d, m, p, internal), (d, m, p, internal, dimension)
            if dimension:
                betti.append({"homological": p, "internal": internal, "dimension": dimension})
    return {"variables": d, "relation_degree": m, "internal_bound": bound,
            "hilbert_function": [len(algebra.basis(n)) for n in range(bound + 1)],
            "nonzero_betti": betti}


def main():
    results = [check(3, 3, 5), check(4, 4, 5)]
    print(json.dumps({"status": "PASS", "arithmetic": "rational, exact",
                      "method": "reduced bar complex with Fermat relation reduction",
                      "scope": "all homological degrees in internal degrees 1 through 5; no all-degree K2 claim",
                      "examples": results}, indent=2))


if __name__ == "__main__":
    main()
