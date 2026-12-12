"""Exact checks for bn-cycle, sb-rigid, bc-class and bp-count (Hermitian permutation cases).

Run with Python, NumPy and SymPy. No floating-point spectral tests are used.
The general extension criterion is proved in papers/sections/braid-window.tex.
"""

from itertools import product
from math import gcd

import numpy as np
from sympy import SparseMatrix
from sympy.polys.matrices import DomainMatrix


def cycle(d):
    """Check the mixed sign/shift example, including its projective Lie algebra."""
    n = d - 1

    def swap(a, b):
        if a == b:
            return a, b, 1
        if a == n:
            return (b + 1) % n, n, 1
        if b == n:
            return n, (a - 1) % n, 1
        return b, a, -1

    identity = np.eye(d, dtype=np.int64)
    tensor = np.zeros((d, d, d, d), dtype=np.int64)
    for a, b in product(range(d), repeat=2):
        i, j, sign = swap(a, b)
        tensor[i, j, a, b] = sign
    assert np.array_equal(tensor.trace(axis1=0, axis2=2), identity)
    matrix = tensor.reshape((d*d, d*d))
    blocks = tensor.transpose(0, 2, 1, 3).reshape(matrix.shape)
    square_identity = np.eye(d*d, dtype=np.int64)
    assert np.array_equal(matrix @ matrix, square_identity)
    assert np.array_equal(blocks.T @ blocks, square_identity)
    for a, b, c in product(range(d), repeat=3):
        i, j, s = swap(a, b)
        k, l, t = swap(j, c)
        u, v, r = swap(i, k)
        a1, b1, s1 = swap(b, c)
        c1, d1, t1 = swap(a, a1)
        e1, f1, r1 = swap(d1, b1)
        assert (u, v, l, s*t*r) == (c1, e1, f1, s1*t1*r1)

    # Lie condition (I+F)(C tensor I + I tensor H)(I-F) = 0.
    columns = []
    for a, b in product(identity, repeat=2):
        unit = np.outer(a, b)
        for first, second in [(unit, identity), (identity, unit)]:
            deriv = np.kron(first, second)
            change = (square_identity + matrix) @ deriv @ (square_identity - matrix)
            columns.append(change.ravel())
    system = np.stack(columns, axis=1)
    nonzero = system[np.any(system != 0, axis=1)]
    rank = DomainMatrix.from_Matrix(SparseMatrix(nonzero)).rank()
    assert 2*d*d - 2 - rank == 1


def chain(d, a):
    """Compare block multiplication to the groupoid law over Z/d."""
    idx = range(d)
    blocks = {((j - a*i) % d, (i - a*j) % d): (i, j)
              for i, j in product(idx, repeat=2)}
    assert len(blocks) == d*d
    for x, s, y, t in product(idx, repeat=4):
        i, j = blocks[(x+s) % d, y]
        nonzero = (x + a*i - y - t - a*j) % d == 0
        assert nonzero == ((x - a*s - y - (1+a)*t) % d == 0)
        if nonzero:
            u = (x - (1+a)*t) % d
            result = ((i - a*(x+a*i)) % d, (j - a*(y+t+a*j)) % d)
            assert result == (u, (u+s+t) % d)

    if gcd(d, 1+2*a) == 1:
        b = a * pow(1+a, -1, d) % d

        def left(x, y, z):
            return (a*x+y) % d, ((1-a*a)*x-a*y) % d, z

        def right(x, y, z):
            return x, (b*y+z) % d, ((1-b*b)*y-b*z) % d

        for point in [(1, 0, 0), (0, 1, 0), (0, 0, 1)]:
            assert left(*right(*left(*point))) == right(*left(*right(*point)))
    admissible = all(gcd(1+a*j, d) == 1 for j in range(-1, d-1))
    assert admissible == (pow(a, d, d) == 0)


def periods(d):
    """Verify the conjugating permutations and count the classes in bp-count."""
    idx = range(d)
    admissible = [a for a in idx if gcd(1-a*a, d) == 1]

    def same(a, b):
        return gcd(d, a) == gcd(d, b) and b*(b-a) % d == 0

    def swap(a, i, j):
        first = (j + a*i) % d
        return first, (i - a*first) % d

    count = 0
    for a, b in product(admissible, repeat=2):
        if not same(a, b):
            continue
        count += 1
        k = gcd(d, a)
        m = d // k
        c = next(c for c in range(1, m + 1) if (a*c-b) % d == 0)
        perm = [(i % k + k*c*(i//k)) % d for i in idx]
        assert sorted(perm) == list(idx)
        for i, j in product(idx, repeat=2):
            u, v = swap(a, i, j)
            assert (perm[u], perm[v]) == swap(b, perm[i], perm[j])

    nilpotents = [a for a in admissible if pow(a, d, d) == 0]
    for k in {gcd(d, a) for a in nilpotents}:
        reps = []
        for a in nilpotents:
            if gcd(d, a) != k:
                continue
            if not any(same(a, b) for b in reps):
                reps.append(a)
            period = next(j for j in range(1, d+1)
                          if same(a, a*pow(1+j*a, -1, d) % d))
            assert period == d // gcd(d, k**3)
        m = d // k
        modulus = m // gcd(k, m)
        assert len(reps) == sum(gcd(i, modulus) == 1 for i in range(modulus))
        assert len(reps) % period == 0
    return count


if __name__ == "__main__":
    for dimension in range(4, 9):
        cycle(dimension)
    print("bn-cycle: d=4..8, projective Lie dimension 1")
    total = 0
    for dimension in range(4, 21):
        for parameter in range(dimension):
            if gcd(dimension, 1-parameter**2) == 1:
                chain(dimension, parameter)
                total += 1
    print("bc-class: d=4..20, verified pairs:", total)
    print("bp-edge, bp-count: d=4..64, verified conjugacies:",
          sum(periods(d) for d in range(4, 65)))
