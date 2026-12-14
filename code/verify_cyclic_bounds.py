#!/usr/bin/env python3
"""Sample exact checks of two arithmetic steps, not of an entire machine."""
from itertools import product
from math import comb


def check_codes():
    base = 3
    scale = base**4
    values = set()
    for length in range(1, 7):
        unit = scale**length
        for word in product([1, 2], repeat=length):
            code = int("".join(map(str, word)), base)
            for count in range(length + 1):
                for error in [1, 2, (unit - 1) // code, base**length]:
                    assert 0 < error * code < unit
                    value = error * (unit**3 + unit * code) - count
                    assert unit**3 <= value < unit**4
                    assert value not in values
                    values.add(value)
    print("PASS distinct codes", len(values))


def check_sign():
    count = 0
    for d in range(2, 51):
        for s in range(1, 201):
            b = d * (s + 1)
            assert comb(b + d - 1, d - 1) < d * comb(b - s - 1 + d - 1, d - 1)
            count += 1
    print("PASS strict inequalities", count)


if __name__ == "__main__":
    check_codes()
    check_sign()
