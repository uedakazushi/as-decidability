"""Exact local tests in prime-period.tex. Run with Python 3.9 or later."""
from fractions import Fraction
from itertools import product
from math import gcd, prod


def check_branches():
    pairs = [(a, b) for a, b in product(range(1, 4), repeat=2) if a + b <= 4]
    determinants = {prod(a) + prod(b) for triple in product(pairs, repeat=3)
                    for a, b in [zip(*triple)]}
    assert determinants == {*range(2, 15), 16, 19, 20, 28}
    print("Three incident edges: determinants", sorted(determinants))


def check_paths():
    # Each row is the restriction of one output to the five vertices.
    rows = [[r for r in product(range(3), repeat=5)
             if r[i] == r[i+1] == 0 and sum(r) <= 2] for i in range(4)]
    assert all(len(choices) == 10 for choices in rows)
    divisors, ends = set(), set()
    count = valid = 0
    for y in product(*rows):
        count += 1
        a = [1 + y[i+1][i] for i in range(3)]
        b = [1 + y[i][i+2] for i in range(3)]
        v = [prod(a[:i]) * prod(b[i:]) for i in range(4)]
        assert all(v[i+1]*b[i] == v[i]*a[i] for i in range(3))
        g = gcd(*(v[i]*(y[j][i] - y[j][i+1]) + v[j]*(y[i][j] - y[i][j+1])
                  for i, j in ((0, 2), (0, 3), (1, 3))))
        divisors.add(g)
        if g:
            continue
        valid += 1
        m1 = 1 + max(0, b[0]-a[0], a[1]-b[1])
        m2 = 1 + max(0, b[1]-a[1], a[2]-b[2])
        assert m1 in (1, 2, 3) and m2 in (1, 2, 3)
        assert m1*b[1] == m2*a[1]
        m0, m3 = Fraction(m1*a[0], b[0]), Fraction(m2*b[2], a[2])
        ends.update((m0, m3))
        # Additional local constraints for the even-cycle argument in NOTES.
        if m1 == 3:
            assert m0 == m2 == 1
        if m2 == 3:
            assert m1 == m3 == 1
        if m1 == m2 == 2:
            assert m0 == m3 == 1
    assert count == 10**4
    assert divisors == {*range(19), 20, 25}
    assert ends == {1, Fraction(3, 2), 2, 3, 4, 6}
    print(f"Four consecutive edges: {count} cases, {valid} with gcd zero")
    print("Gcd values", sorted(divisors))
    print("Endpoint values", sorted(map(str, ends)))
    return ends


def check_disjoint(ends):
    twice = {int(2*m) for m in ends}
    assert twice == {2, 3, 4, 6, 8, 12}
    values = {abs(a*x + b*y) for x, y in product(twice, repeat=2)
              for a, b in product(range(-2, 3), repeat=2)}
    for n in values - {0}:
        remainder = n
        for p in (2, 3, 5, 7, 11, 13, 17, 19):
            while remainder % p == 0:
                remainder //= p
        assert remainder == 1, n
    print("Disjoint edges: all nonzero discrepancies have prime factors <= 19")


if __name__ == "__main__":
    check_branches()
    check_disjoint(check_paths())
