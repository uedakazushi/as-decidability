"""Exact finite checks for pm-sweep and the numbers in pm-resolution.

Run python3 code/verify_projection_sweep.py from the repository root.
The test family has relations ab - (a+1)(b+1) ba for a>b.
D projects onto relations along increasing words, D' along decreasing words.
The checks use basis vectors of the full tensor powers, before quotienting.
"""

from fractions import Fraction
from itertools import product
from math import comb


def act(vector, i, operator):
    """Apply D, its reverse D', or P = 1 - D' to the adjacent pair at i."""
    result = {}

    def add(word, coefficient):
        result[word] = result.get(word, 0) + coefficient
        if not result[word]:
            del result[word]

    for word, c in vector.items():
        a, b = word[i:i + 2]
        switch = a > b if operator == "D" else a < b
        if operator == "P":
            if not switch:
                add(word, c)
        elif switch:
            add(word, c)
        if switch:
            factor = (a + 1) * (b + 1)
            q = factor if a > b else Fraction(1, factor)
            swapped = word[:i] + (b, a) + word[i + 2:]
            add(swapped, q * c if operator == "P" else -q * c)
    return result


def sweep(vector, n):
    result = {}
    for k in range(n - 1):
        term = vector
        for i in range(k, -1, -1):
            term = act(term, i, "D")
        for word, c in term.items():
            result[word] = result.get(word, 0) + (-1)**k * c
        vector = act(vector, k, "P")
    return {word: c for word, c in result.items() if c}


def check_word(word):
    n = len(word)
    x = {word: 1}
    y = sweep(x, n)
    assert act(y, 0, "D") == y
    for j in range(n - 1):
        r = act(x, j, "D")
        z = sweep(r, n)
        if j == 0:
            assert z == r
        assert act(z, j, "D") == z
    if n == 3:
        for i, op in ((0, "D"), (1, "D'")):
            z = act(act(act(x, i, op), 1 - i, op), i, op)
            assert act(z, 1 - i, op) == z


def check_betti(d):
    b = 0
    for i in range(d + 1):
        b = comb(d, i) * comb(d + i - 1, i) - b
        assert b > 0 if i < d else b == 0
        if i == d - 1:
            assert b == comb(2 * d - 1, d)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable the identities.")
    count = 0
    for d in range(2, 5):
        for n in range(2, 7):
            for word in product(range(d), repeat=n):
                check_word(word)
                count += 1
    for d in range(2, 101):
        check_betti(d)
    print(f"checked {count} words and Betti identities for d=2,...,100")
