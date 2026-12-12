"""Independent adjacent-flattening tangent checks (finite field, d = 4, 5).

Run with python3 code/verify_quantum_components.py. Uses only the standard
library. Labels here start at zero. The rank check uses tensor coefficients,
not the deformation differential from the paper. It checks tangent dimensions
at explicit points, not the local ring or generic component classification.
"""
from itertools import combinations, combinations_with_replacement, product
from math import comb

P = 1000000007


def weight(d, neg, pos):
    return tuple(pos.count(i) - neg.count(i) for i in range(d))


def parameters(d, pos):
    # q_ij=5^a_ij. For the weight with negative entries 0 and 1, use
    # a_m0 as a free pivot for each m>=2 so that mu_m = 5^19.
    a = [[0] * d for _ in range(d)]
    for n, (i, j) in enumerate(combinations(range(d), 2)):
        a[i][j] = 7**n
        a[j][i] = -a[i][j]
    if pos:
        g = weight(d, (0, 1), pos)
        for m in range(2, d):
            a[m][0] = sum(a[m][j] * g[j] for j in range(1, d)) - 19
            a[0][m] = -a[m][0]
    return [[pow(5, e, P) for e in row] for row in a]


def resonances(q):
    d = len(q)
    found = set()
    for n in (1, 2):
        for neg in combinations(range(d), n):
            outside = [m for m in range(d) if m not in neg]
            for pos in combinations_with_replacement(outside, n):
                g = weight(d, neg, pos)
                values = []
                for m in outside:
                    value = 1
                    for j in range(d):
                        value = value * pow(q[m][j], g[j], P) % P
                    values.append(value)
                if len(set(values)) == 1:
                    found.add((neg, pos))
    return found


def trace(q, w):
    value = 1
    for i, j in combinations(w, 2):
        if i > j:
            value = -value * q[j][i] % P
    return value


def tangent_rows(q):
    # Each adjacent flattening is a sum of disjoint rank-one rectangles,
    # one per unordered pair. Enforce left_kernel * delta * right_kernel = 0.
    d = len(q)
    letters = range(d)
    for p in letters:
        def word(a, b):
            w = a + b
            return w[-p:] + w[:-p]

        left, right = [], []
        for i, j in combinations_with_replacement(letters, 2):
            if i == j:
                left.append({(i, i): 1})
            else:
                b = tuple(m for m in letters if m not in (i, j))
                left.append({(i, j): trace(q, word((j, i), b)),
                             (j, i): -trace(q, word((i, j), b))})
        for b in product(letters, repeat=d - 2):
            if len(set(b)) != len(b):
                right.append({b: 1})
                continue
            c = tuple(sorted(b))
            if b != c:
                a = tuple(m for m in letters if m not in b)
                right.append({b: trace(q, word(a, c)), c: -trace(q, word(a, b))})
        for u in left:
            for v in right:
                yield {word(a, b): x * y % P for a, x in u.items() for b, y in v.items()}


def rank(rows):
    pivots = {}
    for row in rows:
        while row:
            col = min(row)
            x = row[col]
            if col not in pivots:
                inv = pow(x, -1, P)
                pivots[col] = {k: v * inv % P for k, v in row.items()}
                break
            for k, v in pivots[col].items():
                y = (row.get(k, 0) - x * v) % P
                if y:
                    row[k] = y
                else:
                    row.pop(k, None)
    return len(pivots)


if __name__ == "__main__":
    for d in (4, 5):
        for pos in ((), (2, 2), (2, 3)):
            q = parameters(d, pos)
            found = resonances(q)
            expected = set()
            if pos:
                positives = combinations_with_replacement((2, 3), 2) if d == 4 else [pos]
                expected = {((0, 1), x) for x in positives}
            assert found == expected, (d, pos, found)
            dimension = d**d - rank(tangent_rows(q))
            target = d**3 - 2*d + 2 + comb(d - 1, 2) + len(found)
            assert dimension == target, (d, pos, dimension, target)
            print(f"d={d} pos={pos} resonances={len(found)} tangent={dimension}")
