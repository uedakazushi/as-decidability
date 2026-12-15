"""fopw-list と fopw-four の有限検算。一般次元の証明は論文を参照。"""

from collections import Counter
from itertools import combinations_with_replacement, permutations
from math import gcd


def weight_check(n, k):
    h = pow(k, -1, n)
    step = (1 + h) % n
    gamma = [0] + [n - a - (k*a) % n for a in range(1, n)]
    gmat = [[gamma[j-i] for j in range(n)] for i in range(n)]
    for i in range(n):
        value = [row[(i+1) % n] + row[(i+h) % n]
                 - row[i] - row[(i+step) % n] for row in gmat]
        target = [n*((j == i) - (j == (i+step) % n)) for j in range(n)]
        assert value == target
    # 巡回移動で一つの負位置を0に固定する。
    for j in range(1, n):
        assert any(row[j] != row[0] for row in gmat[1:])
    expected = set()
    for i in (0, -step):
        bc = sorted(((i+1) % n, (i+h) % n))
        expected.add(((step+2*i) % n, *bc))
    if 2*step == n:
        expected.update((step, j, j+step) for j in range(1, step))
    actual = set()
    for a in range(1, n):
        allowed = [b for b in range(1, n) if b != a]
        for b, c in combinations_with_replacement(allowed, 2):
            if all(row[b]+row[c] == row[0]+row[a]
                   for i, row in enumerate(gmat) if i not in (0, a)):
                actual.add((a, b, c))
    assert actual == expected, (n, k, actual, expected)


def jacobi(x, y):
    """交代行列 x,y の各成分は係数と二つの変数番号。J の指数別係数を返す。"""
    result = Counter()
    for indices in permutations(range(4)):
        a, i, j, k = indices
        sign = (-1)**sum(r > s for pos, r in enumerate(indices) for s in indices[pos+1:])
        for f, g in ((x, y), (y, x)):
            if (j, k) not in g:
                continue
            c, b0, b1 = g[j, k]
            for b, other in ((b0, b1), (b1, b0)):
                if (i, b) in f:
                    d, p, q = f[i, b]
                    result[tuple(sorted((a, p, q, other)))] += sign*c*d
    assert all(z % 2 == 0 for z in result.values())
    return Counter({mon: z//2 for mon, z in result.items() if z})


def skew(array, i, j, c, a, b):
    array[i % 4, j % 4] = (c, a % 4, b % 4)
    array[j % 4, i % 4] = (-c, a % 4, b % 4)


def check_four():
    # F の定数項と一次項。一次の二つの平方は別々に扱う。
    f0, plus, minus = {}, {}, {}
    for i in range(4):
        skew(f0, i, i+1, 1, i, i+1)
    for i in (0, 1):
        skew(plus, i, i+2, 2, i+1, i+1)
        skew(minus, i, i+2, -2, i+3, i+3)
    for i in range(6):
        q = {}
        if i < 4:
            skew(q, i, i+1, 1, i+2, i+1)
        else:
            skew(q, i, i+2, 1, i+1, i+3)
        degree_zero = jacobi(f0, q)
        degree_one = jacobi(plus, q)
        degree_one.update(jacobi(minus, q))
        for a in range(4):
            assert degree_zero[(a,)*4] == 0
            assert degree_one[(a,)*4] == (-1)**a * (-2) * (i == (a+2) % 4)
        if i >= 4:
            assert not degree_zero
            assert degree_one[(0, 0, 1, 3)] == -8*(i == 4)
            assert degree_one[(0, 1, 1, 2)] == 8*(i == 5)


if __name__ == "__main__":
    cases = 0
    for n in range(3, 33):
        for k in range(1, n-1):
            if gcd(n, k) == 1:
                weight_check(n, k)
                cases += 1
    check_four()
    print(f"verified {cases} pairs (n,k) and six columns of J in dimension four")
