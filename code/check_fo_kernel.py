"""楕円行列の規約、捩れ点、階数の浮動小数点による補助検査。

証明は papers/fo-regularity.tex にある。NumPy 以外は標準ライブラリ。
"""
from math import gcd
import numpy as np

ETA = 0.137 + 0.94j
E = lambda z: np.exp(2j * np.pi * z)


def theta(z):
    m = np.arange(-12, 13)
    return np.sum((-1.)**m * E(z[..., None] * m + ETA * m * (m-1) / 2), axis=-1)


def basis(n, z):
    a = np.arange(n)
    t = theta(z + (a[:, None] * ETA + a) / n)
    return E(a*z + a/(2*n) + a*(a-n)*ETA/(2*n)) * np.prod(t, axis=1)


def operator(n, k, u, v):
    """式 fo-D の c_n を除く。列が入力。"""
    i, j, r = np.indices((n, n, n))
    p = j-i-r
    t = basis(n, v-u)[(p+k*r) % n]
    b = t / (basis(n, -u)[p % n] * basis(n, v)[(k*r) % n])
    d = np.zeros((n*n, n*n), dtype=complex)
    d[((j-r) % n)*n+(i+r) % n, i*n+j] = b
    return d


def near(x, y):
    assert np.linalg.norm(x-y) <= 1e-9 * max(1, np.linalg.norm(x), np.linalg.norm(y))


def span(x, rank):
    a, s, _ = np.linalg.svd(x, full_matrices=False)
    assert s[rank-1] > 1e-7 * s[0]
    if rank < len(s):
        assert s[rank] < 1e-9 * s[0]
    return a[:, :rank]


def check(n, k):
    eye = np.eye(n)
    shift = np.roll(eye, 1, axis=0)
    phase = np.diag(E(np.arange(n)/n))
    tens = np.kron
    u, v, w = .081+.047j, .109-.021j, -.023+.071j
    d = lambda a, b=v: operator(n, k, a, b)
    h = pow(k, -1, n)
    near(d(u+1/n), tens(eye, phase.conj()**k) @ d(u) @ tens(phase**k, eye))
    near(d(u+ETA/n), E(v)*tens(eye, shift.T) @ d(u) @ tens(shift, eye))
    near(d(u, v+1/n), tens(phase, eye) @ d(u) @ tens(phase.conj(), eye))
    b = tens(eye, np.linalg.matrix_power(shift, h))
    near(d(u, v+ETA/n), E(u)*b.T @ d(u) @ b)
    j = d(u) @ d(-u)
    near(j, np.eye(n*n)*np.trace(j)/(n*n))
    l = lambda z: tens(d(z), eye)
    r = lambda z: tens(eye, d(z))
    near(l(u) @ r(u+w) @ l(w), r(w) @ l(u+w) @ r(u))
    for t in (v, 1/(2*n), ETA/(2*n), (1+ETA)/(3*n)):
        a = d(t, t)
        near(a @ d(-t, t), 0)
        rank = n*(n-1)//2
        rel = span(a, rank)
        both = np.column_stack((tens(rel, eye), tens(eye, rel)))
        span(both, 2*rank*n - n*(n-1)*(n-2)//6)


if __name__ == "__main__":
    count = 0
    for n in range(2, 8):
        for k in range(1, n):
            if gcd(k, n) == 1:
                check(n, k)
                count += 1
    print(count, "pairs,", 4*count, "numerical rank checks in degrees 2 and 3")
