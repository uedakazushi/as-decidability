"""Exact checks of psep-main and fta-seam using only the standard library."""
from itertools import permutations, product
from math import comb


def polynomial_binomial(x, k):
    if x < 0:
        return (-1)**k * comb(k-1-x, k)
    return comb(x, k)


def forward_difference(values):
    while len(values) > 1:
        values = [b-a for a, b in zip(values, values[1:])]
    return values[0]


def check_volumes(d):
    degree = 2*d-1

    # Test each formal numerator coordinate separately.
    for r in range(1, d+1):
        def term(n):
            return (-1)**(r+1)*polynomial_binomial(n+degree-r, degree)

        assert all(term(-j) == 0 for j in range(d))
        assert term(1) == int(r == 1)
        assert term(-d) == (-1)**d * int(r == d)
        b = [0]
        for n in range(1, 2*d+3):
            value = sum((-1)**(i+1)*comb(d, i)*b[n-i]
                        for i in range(1, min(n, d)+1))
            if n >= r:
                value += (-1)**(r+1)*comb(n-r+d-1, d-1)
            assert value == term(n)
            b.append(value)

    # Exercise every possible degree in the finite difference argument.
    for k in range(d, degree+1):
        for step in (1, 3, 1 + 2**degree * degree**d * d*d):
            assert forward_difference(
                [comb(step*i, k) for i in range(k+1)]) == step**k


def check_rotation(d):
    # q_ij = zeta^(a_i-a_j), zeta of order d. The common row product
    # need not be its own inverse. Work modulo d on exponents.
    weights = [1] + [0]*(d-1)
    row = -sum(weights) % d

    def exponent(word):
        # The coefficient for the sorted word is 1. Each inversion
        # contributes -q_ij for i < j. Account separately for the sign.
        inversions = [weights[i]-weights[j] for u, j in enumerate(word)
                      for i in word[u+1:] if i < j]
        return sum(inversions) % d, (-1)**len(inversions)

    for word in permutations(range(d)):
        e, sign = exponent(word)
        rotated, rotated_sign = exponent(word[1:] + word[:1])
        assert (rotated-e) % d == row
        assert rotated_sign * sign == (-1)**(d-1)


def check_seam(m):
    # Exponents for the nonsymmetric bicharacter alpha(g,h)=zeta^(g0*h1).
    def degree_sum(seq):
        return tuple(sum(z) % m for z in zip(*seq))

    def power(seq):
        return sum(x[0]*y[1] for i, x in enumerate(seq)
                   for y in seq[i+1:]) % m

    group = list(product(range(m), repeat=2))
    for seq in product(group, repeat=3):
        delta = degree_sum(seq)
        first = tuple((a-b) % m for a, b in zip(seq[0], delta))
        normalized = (first,) + seq[1:]
        assert degree_sum(normalized) == (0, 0)
        assert power(normalized) == power(normalized[1:] + normalized[:1])
        correction = -delta[0] * sum(y[1] for y in seq[1:])
        assert power(normalized) == (power(seq) + correction) % m


if __name__ == "__main__":
    for d in range(1, 34):
        check_volumes(d)
    print("Volume recurrence, common roots and integer differences: d=1..33")
    for d in range(2, 9):
        check_rotation(d)
    print("Rotation on every permutation: d=2..8")
    for m in range(2, 7):
        check_seam(m)
    print("Shifted degrees, all triples over (Z/m)^2: m=2..6")
