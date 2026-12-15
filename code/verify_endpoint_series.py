"""Integer checks of bep-algebra, psr-short, rt-count and orc-positive.

For each positive defect separately, compute the two-end sum from the exact
sequence recursion. At the shortest possible interval some terms are on the
diagonal. Also check the two consecutive resolutions in the Ore example.
This checks the numerical identities, not the exactness of the complexes.
"""
from math import comb


def check_weights(d):
    m = (d - 2) // 2
    c = [1] + [2] * m
    weights = [0] * (2 * m + 1)
    for p, x in enumerate(c):
        for q, y in enumerate(c):
            weights[p + q] += x * y
    # For n > d(d-1), the minimum a is reached at s=t=d.
    assert (d * (d - 1) + 1 - 2 * d + d - 1) // d == d - 2 > m
    for a in range(d - 2, d + 2):
        for j in range(1, d - 1):
            delta = [(-1) ** (j + 1)]
            for level in range(1, 2 * m + 1):
                value = int(level == j) - delta[-1] if level < a else 0
                delta.append(value)
            actual = sum(u * v for u, v in zip(weights, delta))
            assert actual == 1 + 2 * min(j - 1, 2 * m - j + 1), (d, a, j)


def check_one_end(d):
    # From the top: the last cokernel is projective, then descend using
    # the equalities of psr-short, with one unit of defect in position j.
    for j in range(1, d - 1):
        delta = [0] * d
        for p in reversed(range(d - 1)):
            delta[p] = int(p + 1 == j) - delta[p + 1]
        assert delta[-2:] == [0, 0]
        assert delta[0] == (-1) ** (j + 1)
        assert max(delta[:d - 2]) == 1
        for depth in (d - 3, d - 2):
            # The largest s+t is 2d. Check the lowest admissible a and
            # the total weighted excess in the one-sided presentation.
            assert (d * (depth + 2) + 1 - 2 * d + d - 1) // d == depth + 1
            assert delta[0] + 2 * sum(delta[1:depth + 1]) == 1, (d, j, depth)


def paths(d, n):
    return comb(n + d - 1, d - 1) if n >= 0 else 0


def syzygies(d, n, variables):
    # Resolve k for d variables, or induce the complex for d-1 variables.
    values = [paths(d - variables, n) if d > variables else int(n == 0)]
    for j in range(variables):
        values.append(comb(variables, j) * paths(d, n - j) - values[-1])
    return values + [0]


def check_cone(d):
    for n in range(2 * d + 1):
        target = syzygies(d, n, d)
        current = syzygies(d, n, d - 1)
        previous = syzygies(d, n - 1, d - 1)
        for j in range(1, d + 1):
            assert target[j] == current[j] + previous[j - 1], (d, n, j)
        actual = paths(d, n) + 2 * sum(target[2:])
        expected = int(n == 0) + sum(
            comb(d, j) * paths(d, n - j) for j in range(1, d + 1)
        )
        assert actual == expected, (d, n)


if __name__ == "__main__":
    for dimension in range(3, 201):
        check_weights(dimension)
        check_one_end(dimension)
    print("bep-algebra, psr-short and rt-count verified 3..200 including boundary")
    for dimension in range(4, 31):
        check_cone(dimension)
    print("cone and cor-width verified 4..30 through width 2d")
