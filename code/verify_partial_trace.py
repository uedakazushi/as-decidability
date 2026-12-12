"""一辺の部分トレースによる (a,b,c)=(1,2,3), q=1 の排除を整数で検証する。"""
from itertools import combinations_with_replacement, product

D = range(3)
P = tuple(product(D, repeat=2))
T = tuple(product(D, repeat=3))
weight = (1, 2, 3)


def component(i, j, k):
    """巡回テンソルの成分が a,b,c のどれかを返す。零には -1 を使う。"""
    return (j - i - 1) % 3 if (i + j + k) % 3 == 0 else -1


def w(i, j, k):
    t = component(i, j, k)
    return 0 if t == -1 else weight[t]


def orbit_column(pos, i, j):
    return [w(*u[:pos], j, *u[pos + 1:]) if u[pos] == i else 0 for u in T]


def rank_mod(rows, prime):
    m = [list(row) for row in rows]
    r = 0
    for j in range(len(m[0])):
        for i in range(r, len(m)):
            if m[i][j] % prime:
                break
        else:
            continue
        m[r], m[i] = m[i], m[r]
        inv = pow(m[r][j], -1, prime)
        for i in range(r + 1, len(m)):
            scale = inv * m[i][j] % prime
            m[i] = [(a - scale * b) % prime for a, b in zip(m[i], m[r])]
        r += 1
    return r


def determinant(rows):
    """整数上の Bareiss 消去。"""
    a = [list(row) for row in rows]
    n = len(a)
    sign = prev = 1
    for k in range(n - 1):
        i = next(i for i in range(k, n) if a[i][k])
        if i != k:
            a[i], a[k] = a[k], a[i]
            sign = -sign
        pivot = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                num = pivot * a[i][j] - a[i][k] * a[k][j]
                a[i][j], remainder = divmod(num, prev)
                assert remainder == 0
        prev = pivot
    return sign * a[-1][-1]


def right(u, row, col):
    i, j = row
    k, l = col
    return sum(w(j, t, l) for t in D if component(i, t, k) == u)


def left(v, row, col):
    i, j = row
    k, l = col
    return sum(w(k, t, i) for t in D if component(l, t, j) == v)


def entry(row, col):
    """4LR - h (I + vec(I) vec(I)^t) の一成分の双線型係数。"""
    i, j = P[row]
    k, l = P[col]
    unit = int(row == col) + int(i == j and k == l)
    return {(u, v): 4 * sum(left(v, P[row], t) * right(u, t, P[col]) for t in P)
            - weight[u] * weight[v] * unit for u, v in P}


def main():
    rank = rank_mod([orbit_column(*s) for s in T], 5)
    assert rank == 25
    pairs = ((0, 0), (0, 4), (1, 5), (1, 6), (2, 7))
    cols = list(product(combinations_with_replacement(D, 3), D))
    rows = []
    for pos in pairs:
        f = entry(*pos)
        for mon in combinations_with_replacement(D, 2):
            row = [0] * len(cols)
            for u, v in P:
                row[cols.index((tuple(sorted(mon + (u,))), v))] += f[u, v]
            rows.append(row)
    det = determinant(rows)
    assert det == -(2**60 * 3**14 * 7**6 * 13**4 * 19**4)
    print(f"orbit rank mod 5 = {rank}, determinant = {det}")


if __name__ == "__main__":
    main()
