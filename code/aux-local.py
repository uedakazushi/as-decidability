"""滑らかな三次曲線の三文字区間での Q=0 の局所解。全計算は有理数上。"""

from itertools import product
from sympy import Matrix, eye, zeros

D = range(3)
pairs = list(product(D, repeat=2))
I = eye(2)
H = [I, Matrix([[0, 1], [0, 0]]), Matrix([[0, 0], [1, 0]])]


def w(x, y, z):
    return [3, 1, 2][(y - x) % 3] if (x + y + z) % 3 == 0 else 0


def blocks(index, entry):
    return Matrix.vstack(*(Matrix.hstack(*(entry(i, j) for j in index)) for i in index))


def total(parts):
    return sum(parts, zeros(2))


def main():
    def phi(y, u):
        return total(w(x, y, u) * H[x] for x in D)

    f = blocks(D, phi)
    ft = blocks(D, lambda u, y: phi(y, u))
    assert f.det() == ft.det() == 35
    inv = f.inv()
    g = {(u, y): inv[2*u:2*u+2, 2*y:2*y+2] for u, y in pairs}
    mat = blocks(pairs, lambda uz, vi: total(
        w(vi[1], y, uz[1]) * H[vi[0]] * g[uz[0], y] for y in D))
    rows = [*range(12), 13, 14]
    cols = [*range(8), 9, 10, 12, 13, 15, 16]
    minor = mat.extract(rows, cols)
    assert (35 * minor).det() == 69347942071915332653100000
    rhs = Matrix.hstack(*(int(v == i) * I for v, i in pairs))
    sol = zeros(2, 18)
    sol[:, :12] = (rhs[:, cols] * minor.inv())[:, :12]
    sol[:, 13:15] = (rhs[:, cols] * minor.inv())[:, 12:]
    assert sol * mat == rhs
    j = {key: sol[:, 2*i:2*i+2] for i, key in enumerate(pairs)}
    s = {(y, z, v): total(j[u, z] * H[v] * g[u, y] for u in D)
         for y, z, v in product(D, repeat=3)}
    for i, v in pairs:
        assert total(w(i, y, z) * s[y, z, v] for y, z in pairs) == int(i == v) * I
    for u, z, v in product(D, repeat=3):
        assert total(w(x, y, u) * s[y, z, v] * H[x] for x, y in pairs) == j[u, z] * H[v]
    b = blocks(pairs, lambda yt, vx: total(
        w(yt[1], z, vx[1]) * s[yt[0], z, vx[0]] for z in D))
    assert b.rank() == 18
    print("Q=0, dim L=2: local section and slide verified, a_i=b_(i+1)=18")


if __name__ == "__main__":
    main()
