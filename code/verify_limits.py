"""Exact finite checks for fc-profile, fr-single, tr-classical, tr-adjacent and bp-parabola."""

from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product
from math import ceil, comb, floor

from sympy import SparseMatrix


def diagrams():
    rows = {}
    for shape in combinations_with_replacement(range(5), 4):
        a = shape[::-1]
        transpose = tuple(sum(x >= j for x in a) for j in range(1, 5))
        count = sum(a) - sum(i < x for i, x in enumerate(a))
        if a > transpose and count % 2 == 0:
            rows["".join(map(str, a))] = count // 2
    expected = "3000 4100 4200 3300 4400 4310 4220 4420 4430 4411 4441"
    assert rows == dict(zip(expected.split(), (1, 2, 2, 2, 3, 3, 3, 4, 4, 4, 5)))
    print("fc-profile", rows)


def rank_loci():
    for d, expected in enumerate([[1, 1, 1, 3, 6, 6], [1, 1, 1, 5, 7, 10, 9],
                                  [3, 3, 5, 7, 10, 14, 16, 14]], 7):
        b = comb(d, 3)
        differences = []
        for q in range(1, d):
            t = d - q
            mu = Fraction(ceil(Fraction((d-1)*t, 2))-1, t)
            f = (d-1)*(d-2)*t*mu / (2*(2*(d-1)-mu))
            bound = b*q*(d-3) // (d*(3*(d-1)-2*q))
            differences.append(b-floor(f)-q*t-bound)
        assert differences == expected
        print("fr-single", d, differences)


def shadows():
    def size(sets):
        return len({s[:i]+s[i+1:] for s in sets for i in range(len(s))})

    for d in range(5, 65):
        q, r = d-3, comb(d, 2)
        initial = list(combinations(range(q+1), q))
        first = tuple(range(q-1)) + (q+1,)
        second = tuple(range(1, q)) + (q+1,)
        third = tuple(range(q-2)) + (q+1, q+2)
        assert size(initial+[first, second]) == r-6
        assert size(initial+[first]) == r-d-1
        assert size(initial+[third]) == r-d
    print("tr-classical: d=5,...,64")


def adjacent():
    # Positions and letters are numbered from zero. Overall norm squared is 20.
    entries = {}

    def insert(i, j, b, c, d):
        entries[i, j, b, c, d] = 1
        entries[j, i, b, c, d] = -1

    for a in range(2):
        insert(0, 1, 0, a, a)
        insert(0, 2, 1, a, a)
    for i, j in product(range(3), repeat=2):
        if i != j:
            pair = [(0, 1), (2, 3), (j, 4)][i]
            insert(*pair, i+2, j+2, 5-i-j)

    def matrix(indices):
        def key(word, positions):
            n = 0
            for i in positions:
                n = 5*n + word[i]
            return n

        other = [i for i in range(5) if i not in indices]
        return SparseMatrix(5**len(indices), 5**len(other),
                            {(key(w, indices), key(w, other)): v for w, v in entries.items()})

    for i in range(2, 5):
        a = matrix([i])
        assert a*a.T == 4*SparseMatrix.eye(5)
    ranks = [matrix([i, i+1]).rank() for i in range(1, 4)]
    assert ranks == [10, 10, 5]
    assert matrix([1, 2]).extract([5*i+j for i in range(5) for j in range(2)], range(125)).rank() == 3
    print("tr-adjacent", ranks)


def parabola():
    for p in [5, 7, 11, 13, 17, 19, 23, 29, 31]:
        a = -pow(2, -1, p)
        for i, x, y in product(range(p), repeat=3):
            u, v, phase = x, y, 0
            for _ in range(3):
                exponent = 2*(v-i)**3 - v**3 + (2*i-v)**3
                assert (exponent + 6*i*i*(v-i)) % p == 0
                phase += exponent
                v = 2*i-v
                u, v = (a*u+v) % p, ((1-a*a)*u-a*v) % p
            assert (u, v, phase % p) == (x, y, 0)
    print("bp-parabola: primes 5,...,31")


if __name__ == "__main__":
    diagrams()
    rank_loci()
    shadows()
    adjacent()
    parabola()
