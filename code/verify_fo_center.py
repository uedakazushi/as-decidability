"""Finite checks for fogn-free, fogn-pi and fogn-center. Run with Python and SymPy."""

from collections import Counter
from itertools import product
from math import gcd
from sympy import Matrix, ZZ, divisors, mobius, zeros
from sympy.matrices.normalforms import smith_normal_form


def smith_factors(matrix):
    return sorted(abs(int(x)) for x in smith_normal_form(matrix, domain=ZZ).diagonal() if x)


def check_polarization(n, k):
    # Construct the incidence matrix and the basis of parameter shifts separately.
    chain = []
    p, q = n, k
    while q:
        b = (p + q - 1) // q
        chain.append(b)
        p, q = q, b * q - p
    g = len(chain)
    vertices = [j for j, b in enumerate(chain) for _ in range(b - 2)]
    length = 1 + len(vertices)
    incidence = zeros(g, g + length)
    shifts = zeros(g + length, length)
    shifts[0, 0] = 1
    chain_matrix = zeros(g)
    for j, b in enumerate(chain):
        incidence[j, j] = 1
        incidence[j, j + 1] = -1
        shifts[j + 1, 0] = 1
        chain_matrix[j, j] = b
        if j:
            chain_matrix[j - 1, j] = chain_matrix[j, j - 1] = -1
    for r, j in enumerate(vertices, 1):
        incidence[j, g + r] = 1
        shifts[g + r, r] = 1
        for h in range(j + 1, g + 1):
            shifts[h, r] = 1
    assert incidence * shifts == zeros(g, length)
    assert incidence * incidence.T == chain_matrix
    assert (shifts.T * shifts).det(method="domain-ge") == n


def exponent_matrix(n, k):
    gamma = [0] + [n - i - (k * i) % n for i in range(1, n)]
    return Matrix(n, n, lambda i, j: gamma[(j - i) % n])


def check_smith(n, k, matrix):
    a = gcd(n, k + 1)
    # Columns e_i - e_0 parametrize the lattice of vectors of sum zero.
    basis = Matrix.eye(n)[:, 1:]
    for j in range(n - 1):
        basis[0, j] = -1
    assert matrix.T == -matrix and matrix * Matrix.ones(n, 1) == zeros(n, 1)
    assert smith_factors(matrix) == ([] if a == n else [a, a] + [n] * (n - a - 2))
    assert smith_factors(basis.T * matrix * basis) == [n] * (n - a)


def check_radical(n, k, matrix, order):
    rows = [list(map(int, row)) for row in matrix.tolist()]
    a = gcd(n, k + 1)
    e = gcd(n, order)
    d = order // e
    ell = e // gcd(a, order)
    radical = Counter()
    restricted = 0
    for v in product(range(order), repeat=n):
        image = [sum(x * y for x, y in zip(row, v)) % order for row in rows]
        if not any(image):
            radical[sum(v)] += 1
        if sum(v) % order == 0 and len(set(image)) == 1:
            restricted += 1
    # Independently generate the numerator predicted for denominator (1-t^D)^n.
    elementary = Counter()
    for u in product(range(e), repeat=n):
        if sum(u) % ell == sum(i * t for i, t in enumerate(u)) % ell == 0:
            elementary[d * sum(u)] += 1
    predicted = Counter()
    for b in product(range(d), repeat=a):
        for r, count in elementary.items():
            predicted[r + (n // a) * sum(b)] += count
    assert radical == predicted
    assert all(radical[n * (order - 1) - j] == c for j, c in radical.items())
    assert sum(radical.values()) * (ell ** 2) * d ** (n - a) == order ** n
    assert restricted * d ** (n - a) == order ** (n - 1)


def check_lifts(m, d):
    # Take T = (1/d,0) and enumerate all m-division points of T.
    counts = Counter(m // gcd(m*d, 1 + d*x, d*y) for x in range(m) for y in range(m))
    predicted = {ell: sum(int(mobius(ell // c))*c*c for c in divisors(ell)
                          if gcd(m // c, d) == 1) for ell in divisors(m)}
    assert counts == Counter(predicted)


if __name__ == "__main__":
    for m, d in product(range(2, 33), range(1, 33)):
        check_lifts(m, d)
    print("Indexed lifts: 992 pairs.")
    count = cases = elements = 0
    for n in range(2, 33):
        for k in range(1, n):
            if gcd(n, k) != 1:
                continue
            check_polarization(n, k)
            matrix = exponent_matrix(n, k)
            check_smith(n, k, matrix)
            count += 1
            for order in range(1, 13):
                if order ** n > 20000:
                    break
                check_radical(n, k, matrix, order)
                cases += 1
                elements += order ** n
    print(f"Smith and polarization: {count} pairs. Radicals: {cases} triples, {elements} vectors.")
