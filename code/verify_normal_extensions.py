#!/usr/bin/env python3
"""Exact obstruction to dropping the Koszul quotient hypothesis.

Compute multiplication by e1e2+e3e4+e5e6 in the six-generator exterior
algebra over Q.  Low-degree injectivity holds but full regularity fails.
The Tor statement in the manuscript is proved by a spectral sequence;
this script does not claim to compute that Tor group independently.
"""
import json
from itertools import combinations
from math import comb

from verify_finite_model import rank


def exterior_product(left, right):
    if set(left).intersection(right):
        return None, 0
    inversions = sum(i > j for i in left for j in right)
    return tuple(sorted(left + right)), (-1) ** inversions


def main():
    d = 6
    g = [(0, 1), (2, 3), (4, 5)]
    checks = []
    ranks = []
    for n in range(d + 1):
        source = list(combinations(range(d), n))
        target = list(combinations(range(d), n + 2))
        target_index = {w: i for i, w in enumerate(target)}
        left_columns, right_columns = [], []
        for w in source:
            left, right = {}, {}
            for term in g:
                for out, pair in ((left, (term, w)), (right, (w, term))):
                    product, coefficient = exterior_product(*pair)
                    if coefficient:
                        index = target_index[product]
                        out[index] = out.get(index, 0) + coefficient
            left_columns.append(left)
            right_columns.append(right)
        assert left_columns == right_columns, "g must be central"
        r = rank(left_columns)
        ranks.append(r)
        checks.append({"source_degree": n, "source_dimension": len(source),
                       "target_dimension": len(target), "rank": r,
                       "kernel_dimension": len(source) - r})
    assert ranks == [1, 6, 15, 6, 1, 0, 0]
    assert [check["kernel_dimension"] for check in checks[:4]] == [0, 0, 0, 14]
    quotient = [comb(d, n) - (ranks[n - 2] if n >= 2 else 0)
                for n in range(d + 1)]
    assert quotient == [1, 6, 14, 14, 0, 0, 0]
    print(json.dumps({"status": "PASS", "arithmetic": "rational, exact",
                      "example": "exterior_6_symplectic_quadratic_element",
                      "multiplication": checks,
                      "quotient_hilbert_function": quotient,
                      "scope": "finite multiplication ranks; not independent Tor computation"},
                     indent=2))


if __name__ == "__main__":
    main()
