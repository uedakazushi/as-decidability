"""Exact checks for fa-quantum, fa-size and cc-step. Python standard library."""
from itertools import product
from math import comb, gcd


def hilbert(weights, shifts):
    """Check the scalar series and cyclic estimate."""
    n = max(shifts) + sum(weights) + 5
    quotient = [shifts.count(j) for j in range(n)]
    paths = [1] + [0] * (n - 1)
    for w in weights:
        for j in range(w, n):
            paths[j] += paths[j - w]
        quotient = [sum(quotient[max(0, i - w + 1):i + 1]) for i in range(n)]
    assert max(i for i, x in enumerate(quotient) if x) == n - 5 - len(weights)
    w, d = max(weights), len(weights)
    for j in range(n):
        expected = sum(comb(j - s + d - 1, d - 1) for s in shifts if j >= s)
        assert sum(quotient[k] * paths[j - k] for k in range(j + 1)) == expected
        assert sum(quotient[j::-w]) * w <= sum(quotient)


def period_three(order):
    """Monomial matrices on row vectors, exponents modulo order."""
    b = order // gcd(order, 3)

    def step(i, k, x):
        j, e = [(k, i - 3 * k), ((k + 1) % b, -i), (k, 0)][x]
        if i == 2:  # T inverse
            j = (j - 1) % b
            e += 3 * j
        return j, e % order

    def pair(i, k, x, y):
        j, a = step(i, k, x)
        u, e = step((i + 1) % 3, j, y)
        return u, (a + e) % order

    for i, k, x in product(range(3), range(b), range(3)):
        y = (x + 1) % 3
        v, h = pair(i, k, y, x)
        assert pair(i, k, x, y) == (v, (h + 1) % order)


def dihedral():
    """Section of D16 -> D8. Track signs and right action for all cuts."""
    group = list(product(range(4), range(2)))
    one = (0, 0)

    def multiply(x, y):
        r = x[0] + (-1 if x[1] else 1) * y[0]
        return (r % 4, x[1] ^ y[1]), (r // 4) % 2

    def word(seq, g=one):
        e = 0
        for h in seq:
            g, a = multiply(g, h)
            e ^= a
        return g, e

    count = 0
    for seq in product(group, repeat=4):
        g, e = word(seq)
        for i in range(1, 4):
            a, left = word(seq[:i])
            b, right = word(seq[i:])
            c, twist = multiply(a, b)
            assert (g, e) == (c, left ^ right ^ twist)
        if g == one:
            count += 1
            assert word(seq[1:] + seq[:1]) == (one, e)
            assert all(word(seq, start) == (start, e) for start in group)
    assert count == 512


if __name__ == "__main__":
    total = 0
    for d in range(2, 7):
        for weights in product(range(1, 4), repeat=d):
            hilbert(weights, [0, 0, 1, 3])
            total += 1
    for order in range(1, 121):
        period_three(order)
    dihedral()
    print(f"Hilbert tables {total}, orders 1..120, D8 words 4096 (512 neutral): OK")
