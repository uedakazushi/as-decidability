#!/usr/bin/env python3
"""Exact checks for the indexed hyperplane theorem (ihp-cutoff and ihp-sharp).

Universal Hilbert and Koszul calculations use ZZ and QQ polynomials. No sampling, numerical
rank, probabilistic tests or division by a parameter are used.
"""
from itertools import product

from flint import fmpq_mat
import sympy as sp

from recognize_commutative_ci import components, bad_flag


def words(n):
    return map("".join, product("xyz", repeat=n))


def universal(boundary=False):
    ring = sp.ZZ.poly_ring("b", "c", "d", "e", "f")
    b, c, d, e, f = ring.gens
    one = ring.one
    rels = [{"yz": one, "x": -one, "": -b},
            {"zx": one, "yy": one, "y": c, "": d},
            {"xy": one, "zz": one, "z": e, "": f}]
    if boundary:
        rels[0] = {"yz": one, "": -one}
    pivots = {}
    snapshots = {0: {}, 1: {}}
    pending = []
    counts = []

    def reduce_row(row):
        while row:
            p = max(row, key=lambda s: (len(s), s.count("x"), s))
            a = row[p]
            if p not in pivots:
                if a == one:
                    pivots[p] = row
                elif a == -one:
                    pivots[p] = {u: -v for u, v in row.items()}
                else:
                    pending.append(row)
                return
            for u, v in pivots[p].items():
                value = row.get(u, ring.zero) - a*v
                if value:
                    row[u] = value
                else:
                    row.pop(u, None)

    # Multiplication by central t embeds each previous presentation into
    # the next word presentation before imposing the new relations.
    for n in range(2, 7 if boundary else 8):
        for i in range(n-1):
            for u in words(i):
                for v in words(n-2-i):
                    for r in rels:
                        reduce_row({u+s+v: a for s, a in r.items()})
        while pending:
            old, pending = pending, []
            size = len(pivots)
            for row in old:
                reduce_row(row)
            assert not pending or len(pivots) > size
        cols = (3**(n+1)-1)//2
        if n <= 5:
            snapshots[n] = pivots.copy()
        counts.append((len(pivots), cols-len(pivots)))
    if boundary:
        assert counts == [(3, 10), (20, 20), (86, 35), (308, 56), (1003, 90)]
        print("boundary unit pivots and dimensions", counts)
        return
    assert counts == [(3, 10), (20, 20), (86, 35), (308, 56),
                      (1009, 84), (3156, 124)]
    print("universal unit pivots and dimensions", counts)
    koszul_ranks(snapshots)


def koszul_ranks(snapshots):
    """d_3 in the left A complex. Order of R is 2*r_i, [t,x_i].

    r_i uses symmetric lifts of t-linear terms. Each normal form uses
    exactly the pivots of the indicated degree, never higher relations.
    """
    ring = sp.QQ.poly_ring("b", "c", "d", "e", "f")
    b, c, d, e, f = ring.gens
    one = ring.one
    two = one + one
    ext = [{"yz": two, "xt": -one, "tx": -one, "tt": -two*b},
           {"zx": two, "yy": two, "yt": c, "ty": c, "tt": two*d},
           {"xy": two, "zz": two, "zt": e, "tz": e, "tt": two*f}]

    def normal(word, deg):
        row = {word: one}
        rem = {}
        pivots = snapshots[deg]
        while row:
            u = max(row, key=lambda s: (len(s), s.count("x"), s))
            a = row[u]
            if u not in pivots:
                rem[u] = row.pop(u)
            else:
                for k, v in pivots[u].items():
                    row[k] = row.get(k, ring.zero) - a*ring.convert(v)
                    if not row[k]:
                        del row[k]
        return rem

    def d3(n):
        matrix = []
        basis = [s for j in range(n-2) for s in words(j) if s not in snapshots[n-3]]
        for k in "xyzt":
            for s in basis:
                row = {}

                def add(i, g, a):
                    for w, z in normal(s + (g if g != "t" else ""), n-2).items():
                        col = i, w
                        row[col] = row.get(col, ring.zero) + a*z
                        if not row[col]:
                            del row[col]

                for i, h in enumerate("xyz"):
                    if k == "t":
                        add(i, h, one)
                    if k == h:
                        add(i, "t", -one)
                    for word, coef in ext[i].items():
                        if k == word[0]:
                            add(i+3, word[1], coef)
                matrix.append(row)
        return unit_rank(matrix)

    def unit_rank(matrix):
        rank = 0
        while any(matrix):
            choices = [(len(r), i, k) for i, r in enumerate(matrix)
                       for k, x in r.items() if x.is_ground]
            assert choices, "nonzero remainder without a constant pivot"
            _, i, col = min(choices)
            pivot = matrix.pop(i)
            inv = one.exquo(pivot[col])
            for row in matrix:
                if col in row:
                    q = inv*row[col]
                    for j, v in pivot.items():
                        row[j] = row.get(j, ring.zero) - q*v
                        if not row[j]:
                            del row[j]
            rank += 1
        return rank

    def d4(n):
        matrix = []
        for j in range(n-3):
            for s in words(j):
                if s not in snapshots[n-4]:
                    matrix.append({(g, w): z for g in "xyzt"
                                   for w, z in normal(s + (g if g != "t" else ""), n-3).items()})
        return unit_rank(matrix)

    ranks = [d3(n) for n in range(3, 8)]
    inj = [d4(n) for n in range(4, 8)]
    assert ranks == [4, 15, 36, 70, 120] and inj == [1, 4, 10, 20]
    print("universal d3 and d4 ranks", ranks, inj)


def example_rows():
    def row(s):
        a = [0]*16
        for w in s.split():
            i = 4*"xyzt".index(w[-2])+"xyzt".index(w[-1])
            a[i] += -1 if w.startswith("-") else 1
        return a
    return [row(s) for s in ("xt -tx", "yt -ty", "zt -tz",
                             "yz -xt", "zx yy", "xy zz")]


def right_reductions(rows, nmax):
    """A_n = (A_{n-1} tensor U) / image(A_{n-2} tensor R)."""
    dims = [1, 4]
    red = [None, [[int(i == j) for j in range(4)] for i in range(4)]]
    for n in range(2, nmax+1):
        d, e = dims[-2:]
        mat = fmpq_mat(d*len(rows), 4*e)
        for i in range(d):
            for j, rel in enumerate(rows):
                for a, c in enumerate(rel):
                    if c:
                        for k, v in enumerate(red[-1][4*i+a//4]):
                            if v:
                                mat[len(rows)*i+j, 4*k+a%4] += v*c
        mat, rank = mat.rref()
        piv = [next(j for j in range(4*e) if mat[i, j]) for i in range(rank)]
        free = sorted(set(range(4*e)).difference(piv))
        q = [[int(j == k) for k in free] for j in range(4*e)]
        for i, j in enumerate(piv):
            q[j] = [-mat[i, k] for k in free]
        dims.append(len(free))
        red.append(q)
    return dims, red


def sharp():
    rows = example_rows()
    a, red = right_reductions(rows, 7)
    assert a == [1, 4, 10, 20, 35, 56, 84, 124]
    dual = components([[str(x) for x in v] for v in sp.Matrix(rows).nullspace()])
    e = [len(x[0]) for x in dual]+[0]*3
    assert e[:5] == [1, 4, 6, 4, 1] and bad_flag(dual[2][1]) is None
    top = dual[4][1]
    det = [fmpq_mat([[top[i*4**(4-q)+j][0] for j in dual[4-q][0]]
                     for i in dual[q][0]]).det() for q in (1, 2, 3)]
    assert all(det)
    assert all(not top[64*i+16*j+4*k+l][0] for i, j, k, l in product(range(3), repeat=4))
    print("A", a, "E", e[:5], "pairings", list(map(str, det)), "P and top restriction OK")
    for n in range(1, 8):
        # Right E Koszul complex, A_q^* tensor E_{n-q}.
        ranks = [0]
        for q in range(1, n+1):
            j = n-q
            if j >= 4:
                ranks.append(0)
                continue
            mat = fmpq_mat(a[q]*e[j], a[q-1]*e[j+1])
            for u in range(a[q-1]):
                for g in range(4):
                    for v, x in enumerate(red[q][4*u+g]):
                        if not x:
                            continue
                        for k, w in enumerate(dual[j][0]):
                            col = (dual[j+1][1][g*4**j+w] if j else
                                   [int(i == g) for i in range(4)])
                            for h, y in enumerate(col):
                                if y:
                                    mat[v*e[j]+k, u*e[j+1]+h] += x*y
            ranks.append(mat.rank())
        ranks.append(0)
        hom = [a[q]*e[n-q]-ranks[q]-ranks[q+1] for q in range(n+1)]
        print(n, ranks[1:-1], hom)
        assert all(h >= 0 for h in hom)
        if n <= 6:
            assert not any(hom)


if __name__ == "__main__":
    universal()
    universal(boundary=True)
    sharp()
    print("PASS")
