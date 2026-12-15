"""Check mt-main and mt-ci on dense ternary systems over F_1009 (NumPy)."""
from itertools import permutations, product
from functools import reduce
from math import comb
import numpy as np

P = 1009
D, M = 3, 16
I = np.eye(M, dtype=np.int64)


def eliminate(mat, augment=False):
    """Row-reduce, optionally carrying an identity matrix for inversion."""
    a = mat.copy() % P
    n, m = a.shape
    if augment:
        assert n == m
        a = np.column_stack([a, np.eye(n, dtype=np.int64)])
    pivots = []
    for j in range(m):
        i = len(pivots)
        rows = np.flatnonzero(a[i:, j])
        if not rows.size:
            continue
        pivots.append(j)
        a[[i, i + rows[0]]] = a[[i + rows[0], i]]
        a[i] = a[i] * pow(int(a[i, j]), -1, P) % P
        c = a[:, j].copy()
        c[i] = 0
        a = (a - c[:, None] * a[i]) % P
    if augment:
        assert len(pivots) == m
        return a[:, m:]
    return a, pivots


def kernel(a):
    b, pivots = eliminate(a)
    free = sorted(set(range(a.shape[1])) - set(pivots))
    k = np.eye(a.shape[1], dtype=np.int64)[free]
    k[:, pivots] = -b[:len(pivots), free].T % P
    assert not (k @ a.T % P).any()
    return k


def clifford():
    z = np.diag([1, -1])
    x = np.array([[0, 1], [1, 0]])
    j = next(i for i in range(P) if i*i % P == P - 1)
    g = [reduce(np.kron, [z]*s + [w] + [np.eye(2, dtype=np.int64)]*(3-s))
         for s in range(4) for w in [x, j*x@z]]
    g.append(reduce(np.kron, [z]*4))
    for a, b in product(range(9), repeat=2):
        assert not ((g[a]@g[b]+g[b]@g[a]-2*(a == b)*I) % P).any()
    return np.array(g).reshape(D, D, M, M)


def transfer(blocks, tensor):
    # Blocks act on row vectors, indexed by input letter and output letter.
    words = list(product(range(D), repeat=3))
    out = []
    for v in words:
        total = np.zeros_like(I)
        for u, c in zip(words, tensor):
            if c:
                t = reduce(lambda a, b: a@b % P,
                           [blocks[i, j] for i, j in zip(u, v)])
                total += c*t
        out.append(total % P)
    return np.array(out)


def check(seed):
    rng = np.random.default_rng(seed)
    ell = rng.integers(P, size=(D, D, D), dtype=np.int64)
    # R_A is orthogonal to the skew tensors and the three quadrics.
    skew = []
    for i in range(D):
        for j in range(i):
            v = np.zeros((D,D), dtype=np.int64)
            v[i,j], v[j,i] = 1, -1
            skew.append(v)
    perp = np.array(skew+list(ell.transpose(0,2,1)@ell)).reshape(6,9) % P
    eye = np.eye(D, dtype=np.int64)
    constraints = np.vstack([np.kron(eye,perp),np.kron(perp,eye)])
    w, = kernel(constraints)
    assert len(eliminate(w.reshape(D,9))[1]) == D
    assert kernel(np.vstack([np.kron(eye,constraints),
                             np.kron(constraints,eye)])).shape == (0,81)
    sign = np.zeros((D,D,D), dtype=np.int64)
    for i,j,k in permutations(range(D)):
        sign[i,j,k] = (j-i)*(k-i)*(k-j)//2
    sign = sign.flatten()
    blocks = np.einsum('abi,abst->iast', ell, clifford()) % P
    full = blocks.transpose(0,2,1,3).reshape(D*M,D*M)
    inverse = eliminate(full, True).reshape(D,M,D,M)
    rev = inverse.transpose(0,2,3,1)
    image = transfer(blocks, w)
    top = image[np.flatnonzero(sign)[0]]
    assert not ((image-sign[:,None,None]*top) % P).any()
    invtop = eliminate(top, True)
    assert not ((transfer(rev, sign)-w[:,None,None]*invtop.T) % P).any()
    assert len(eliminate(rev.transpose(0,2,1,3).reshape(D*M,D*M))[1]) == D*M


if __name__ == '__main__':
    for seed in range(8):
        check(seed)
    for n in range(5,101):
        for a in range(21):
            actual = {n+a-r-s for r in [0,1,2,3,n] for s in range(a+1)}
            assert actual == set(range(a+1)) | set(range(n-3,n+a+1))
        assert all((n-r)*comb(r,2) > r*(n-r) for r in range(4,n))
        c = max(i for i in range(n) if comb(i+1,2) < n)
        assert (n-c-1)//2 >= 1
    print('OK: 8 ternary systems, both directions of mt-top, fl-gap and mb-uniform arithmetic')
