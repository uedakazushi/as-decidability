#!/usr/bin/env python3
"""Exact checks for wqe-family at middle multiplicity m=4, total width d=6.

Run from the repository root:
    python code/verify_weight_quotient_examples.py

The parameter t is formal. Every rewrite has a single monomial output with
coefficient 0 or +/-t**n, so a normal form stores the exponent separately.
The checks cover every cubic critical overlap and every row of the top-degree
pairing. They supplement the general-m proof in
papers/sections/weight-quotient-examples.tex; they do not computationally
verify the contraction-rank, non-splitting, or torus statements.

Only the Python standard library is required.
"""

from functools import lru_cache
from itertools import combinations, product
import json


M = 4
D = M + 2


def pair_rule(x, y):
    """Letters 0,1 are A,B; letters 2,...,M+1 are C_i.

    Return (replacement_word, sign, t_exponent), or None for a normal pair.
    The normal ordering is A < B < C_1 < ... < C_m. Distinct C_i commute;
    the other distinct pairs anticommute. The squares C_i**2 are -t*A*B.
    """
    if x == y:
        return ((), 0, 0) if x < 2 else ((0, 1), -1, 1)
    if x > y:
        return ((y, x), 1 if y >= 2 else -1, 0)
    return None


@lru_cache(None)
def normal_form(word):
    """Reduce at the leftmost available pair; keep t symbolic."""
    for position in range(len(word) - 1):
        rule = pair_rule(word[position], word[position + 1])
        if rule is not None:
            tail, sign, exponent = rule
            if not sign:
                return ((), 0, 0)
            result, next_sign, next_exponent = normal_form(
                word[:position] + tail + word[position + 2:]
            )
            if not next_sign:
                return ((), 0, 0)
            return result, sign * next_sign, exponent + next_exponent
    return word, 1, 0


def reduce_first_at(word, position):
    """Choose one side of a critical overlap, then reduce to normal form."""
    tail, sign, exponent = pair_rule(word[position], word[position + 1])
    if not sign:
        return ((), 0, 0)
    result, next_sign, next_exponent = normal_form(
        word[:position] + tail + word[position + 2:]
    )
    if not next_sign:
        return ((), 0, 0)
    return result, sign * next_sign, exponent + next_exponent


def main():
    overlaps = 0
    for word in product(range(D), repeat=3):
        if pair_rule(*word[:2]) is not None and pair_rule(*word[1:]) is not None:
            left = reduce_first_at(word, 0)
            right = reduce_first_at(word, 1)
            assert left == right, ("unresolved overlap", word, left, right)
            overlaps += 1

    # Each top pairing row must have one nonzero entry, at the complementary
    # squarefree subset, with coefficient +/-1 independent of t.
    pairing_rows = 0
    for degree in range(D + 1):
        for left in combinations(range(D), degree):
            nonzero_columns = []
            for right in combinations(range(D), D - degree):
                word, sign, exponent = normal_form(left + right)
                if sign and word == tuple(range(D)):
                    assert exponent == 0, ("t-dependent top pairing", left, right)
                    nonzero_columns.append(right)
            complement = tuple(i for i in range(D) if i not in left)
            assert nonzero_columns == [complement], (
                "incorrect top pairing row", left, nonzero_columns, complement
            )
            pairing_rows += 1

    assert overlaps == 56, ("unexpected overlap count", overlaps)
    assert pairing_rows == 64, ("unexpected pairing-row count", pairing_rows)
    print(json.dumps({
        "middle_multiplicity": M,
        "total_width": D,
        "formal_parameter": "t",
        "cubic_critical_overlaps": overlaps,
        "top_pairing_rows": pairing_rows,
        "result": "PASS",
    }, sort_keys=True))


if __name__ == "__main__":
    main()
