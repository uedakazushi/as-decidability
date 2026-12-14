#!/usr/bin/env python3
"""Exact checks for q4n-prime: four-letter resonance blocks.

Only integer exponents and a sign are used for the independent primes.
The smallest case is also checked using rational numbers. This verifies
the finite resonance calculation, not a Koszul cutoff or an open locus.
Run: python3 code/verify_four_block_resonances.py
Dependency: sympy (matrix ranks and small primes).
"""

from fractions import Fraction
from itertools import combinations, combinations_with_replacement

from sympy import Matrix, primerange


def candidates(d):
    """All allowed weights: one or two negative entries, each equal to -1."""
    for count in (1, 2):
        for negative in combinations(range(d), count):
            outside = [i for i in range(d) if i not in negative]
            for positive in combinations_with_replacement(outside, count):
                weight = [0] * d
                for i in negative:
                    weight[i] = -1
                for i in positive:
                    weight[i] += 1
                yield tuple(weight), negative


def verify(s, m, rational_check=False):
    blocks = [tuple(range(4 * a, 4 * a + 4)) for a in range(s)]
    blocks += [(4 * s + a,) for a in range(m)]
    r, d = len(blocks), 4 * s + m
    assert s >= 1 and r >= 4
    colour = {i: a for a, block in enumerate(blocks) for i in block}
    pairs = list(combinations(range(r), 2))
    pair_index = {pair: index for index, pair in enumerate(pairs)}
    primes = list(primerange(2, 10000))[:len(pairs)]

    def multiplier(i, weight):
        exponents = [0] * len(pairs)
        a = colour[i]
        sign = sum(weight[j] for j in blocks[a] if i != j) % 2
        for b, block in enumerate(blocks):
            if a != b:
                exponent = sum(weight[j] for j in block)
                exponents[pair_index[tuple(sorted((a, b)))]] = (
                    exponent if a < b else -exponent
                )
        return sign, tuple(exponents)

    def rational_multiplier(i, weight):
        result = Fraction(1)
        a = colour[i]
        for j, exponent in enumerate(weight):
            b = colour[j]
            if i == j:
                value = Fraction(1)
            elif a == b:
                value = Fraction(-1)
            else:
                prime = primes[pair_index[tuple(sorted((a, b)))]]
                value = Fraction(prime) if a < b else Fraction(1, prime)
            result *= value ** exponent
        return result

    actual = set()
    total = 0
    for weight, negative in candidates(d):
        total += 1
        values = [multiplier(i, weight) for i in range(d) if i not in negative]
        resonant = len(set(values)) == 1
        if rational_check:
            exact = [rational_multiplier(i, weight)
                     for i in range(d) if i not in negative]
            assert resonant == (len(set(exact)) == 1)
        if resonant:
            assert values[0] == (0, (0,) * len(pairs))
            actual.add(weight)

    expected = set()
    for block in blocks[:s]:
        for i in block:
            for j, k in combinations([j for j in block if j != i], 2):
                weight = [0] * d
                weight[i], weight[j], weight[k] = 2, -1, -1
                expected.add(tuple(weight))
        for triple in combinations(block, 3):
            cycle = []
            for i in triple:
                weight = [0] * d
                for j in triple:
                    weight[j] = 2 if j == i else -1
                assert tuple(weight) in actual
                cycle.append(weight)
            assert all(sum(vector[i] for vector in cycle) == 0 for i in range(d))

    assert actual == expected, (actual - expected, expected - actual)
    assert len(actual) == 12 * s
    rank = Matrix(sorted(actual)).rank()
    assert rank == 3 * s
    for block in blocks[:s]:
        for k, ell in combinations(block, 2):
            i, j = [index for index in block if index not in (k, ell)]
            first, second = [0] * d, [0] * d
            first[i], first[j], first[k] = 2, -1, -1
            second[i], second[j], second[ell] = 2, -1, -1
            assert tuple(first) in actual and tuple(second) in actual
            difference = [a - b for a, b in zip(first, second)]
            assert difference[k] == -1 and difference[ell] == 1
            assert all(value == 0 for index, value in enumerate(difference)
                       if index not in (k, ell))
    print(f"s={s}, m={m}, d={d}: candidates={total}, "
          f"resonances={len(actual)}, lattice_rank={rank}, all_multipliers=1"
          + (", rational_check=passed" if rational_check else ""))


if __name__ == "__main__":
    for s, m in ((1, 3), (1, 4), (2, 2), (4, 0)):
        verify(s, m, rational_check=(s, m) == (1, 3))
