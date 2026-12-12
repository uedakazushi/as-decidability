"""Verify the width-four quadratic local obstruction over F_1009.

All integer data are explicit. Kernels are lifted using the same pivot columns
over Q. This checks a local system of consecutive contractions only.
No existence claim for a global Frobenius tensor or a Koszul algebra is made.
"""
from itertools import combinations, product
from math import comb

PRIME = 1009


def check(label, value, expected):
    if value != expected:
        raise ArithmeticError(f"{label}: {value} != {expected}")
    print(f"{label} = {value}")


def transpose(matrix):
    return [list(row) for row in zip(*matrix)]


def reduce_matrix(matrix):
    rows = [[x % PRIME for x in row] for row in matrix]
    pivots = []
    for j in range(len(rows[0])):
        i = len(pivots)
        t = next((t for t in range(i, len(rows)) if rows[t][j]), None)
        if t is None:
            continue
        rows[t], rows[i] = rows[i], rows[t]
        inverse = pow(rows[i][j], -1, PRIME)
        rows[i] = [x * inverse % PRIME for x in rows[i]]
        for u, row in enumerate(rows):
            if u != i and row[j]:
                rows[u] = [(x - row[j] * y) % PRIME for x, y in zip(row, rows[i])]
        pivots.append(j)
    return rows, pivots


def rank(matrix):
    return len(reduce_matrix(matrix)[1])


def kernel(matrix):
    """Columns form a kernel basis in increasing order of free variables."""
    rows, pivots = reduce_matrix(matrix)
    n = len(rows[0])
    free = [j for j in range(n) if j not in pivots]
    out = [[int(i == j) for j in free] for i in range(n)]
    for row, i in zip(rows, pivots):
        out[i] = [-row[j] % PRIME for j in free]
    return out


def determinant(matrix):
    rows = [list(row) for row in matrix]
    n, value = len(rows), 1
    for j in range(n):
        i = next((i for i in range(j, n) if rows[i][j] % PRIME), None)
        if i is None:
            return 0
        if i != j:
            rows[i], rows[j] = rows[j], rows[i]
            value = -value
        value = value * rows[j][j] % PRIME
        inverse = pow(rows[j][j], -1, PRIME)
        for t in range(j + 1, n):
            c = rows[t][j] * inverse % PRIME
            for k in range(j + 1, n):
                rows[t][k] = (rows[t][k] - c * rows[j][k]) % PRIME
    return value


def compositions(m, n):
    if n == 1:
        yield (m,)
    else:
        for first in range(m + 1):
            for tail in compositions(m - first, n - 1):
                yield (first,) + tail


def span_test(label, n, degree, pencil):
    """Full evaluation rank implies that all forms of this degree are spanned."""
    table = []
    for point in compositions(degree, n):
        matrix = pencil(point)
        table.append([
            determinant([[matrix[i][j] for j in cols] for i in rows])
            for rows in combinations(range(len(matrix)), degree)
            for cols in combinations(range(len(matrix[0])), degree)
        ])
    check(label, rank(table), comb(degree + n - 1, degree))


def main():
    # Flattening is lexicographic, with the last index varying fastest.
    i4, j3, r6 = range(4), range(3), range(6)
    M = [list(map(int, row)) for row in
         "001110 000101 001101 010111 000001 111101".split()]
    eye = [[int(i == j) for j in r6] for i in r6]
    N = [u + v for u, v in zip(eye, M)]
    S = [[-x for x in row] for row in M] + eye
    for label, mat in (("R", N), ("R_perp", transpose(S))):
        span_test(label, 3, 4, lambda y: [
            [sum(row[3 * i + j] * y[j] for j in j3) for i in i4] for row in mat
        ])
    K = [[pow(2, (16 * l + 4 * i + k + 1) ** 2, PRIME)
          for i, k in product(i4, i4)] for l in r6]
    check("rank K", rank(K), 6)
    span_test("ker W", 6, 2, lambda x: [
        [sum(x[l] * K[l][4 * i + k] for l in r6) for k in i4] for i in i4
    ])
    F = [[sum(K[l][4 * i + k] * S[3 * i + j][r] for i in i4)
          for r, k in product(r6, i4)] for l, j in product(r6, j3)]
    check("rank F", rank(F), 18)
    P = kernel(F)
    T = [[P[4 * r + k][c] for r in r6] for c, k in product(r6, i4)]
    check("rank T", rank(T), 6)
    W = [[sum(S[3 * i + j][r] * P[4 * r + k][c] for r in r6)
          for i, k in product(i4, i4)] for j, c in product(j3, r6)]
    check("rank W", rank(W), 10)
    check("rank W K^t", rank([[sum(x * y for x, y in zip(w, z))
                                for z in K] for w in W]), 0)
    U = kernel(transpose(W))
    span_test("BC", 3, 6, lambda y: [
        [sum(y[j] * U[6 * j + c][a] for j in j3) for a in range(8)] for c in r6
    ])
    span_test("CD", 6, 2, lambda x: [
        [sum(x[r] * P[4 * r + k][c] for r in r6) for c in r6] for k in i4
    ])
    span_test("ABC (last)", 4, 3, lambda z: [
        [sum(z[k] * P[4 * r + k][c] for k in i4) for c in r6] for r in r6
    ])
    H = [[sum(N[a][3 * i + j] * W[6 * j + c][4 * b + k] for j in j3)
          for i, b, k in product(i4, i4, i4)] for a, c in product(r6, r6)]
    J = [[W[6 * j + c][u] * int(k == v) for u, v in product(range(16), i4)]
         + [T[4 * c + k][r] * int(j == b) for b, r in product(j3, r6)]
         for j, c, k in product(j3, r6, i4)]
    check("rank H", rank(H), 36)
    check("rank J", rank(J), 54)
    check("dim ABC", 4 * rank(W) - rank(H), 4)
    check("dim BCD", 4 * rank(W) + 3 * rank(T) - rank(J), 4)


if __name__ == "__main__":
    main()
