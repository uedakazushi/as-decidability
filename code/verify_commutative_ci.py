#!/usr/bin/env python3
"""Rational regression examples for each branch of ccir-main."""
import itertools
import json
import sympy as sp
from flint import fmpq_mat
from recognize_commutative_ci import recognize, components

a, b, c, d = [sp.eye(4).col(i) for i in range(4)]


def prod(x, y):
    return x*y.T


def wedge(x, y):
    return (prod(x, y)-prod(y, x))/2


def sym(x, y):
    return (prod(x, y)+prod(y, x))/2


def row(m):
    return list(m)


def lift(h, s, cuts):
    """h,s are the two symmetric relation matrices, cuts=(bivector, h,s)."""
    pairs = list(itertools.combinations((a, b, c, d), 2))
    vectors = [h, s]+[wedge(x, y) for x, y in pairs]
    eq = [[u, v]+[2*sum(x*y for x, y in zip(p, w)) for w in vectors[2:]]
          for p, u, v in cuts]
    # A skew relation 2*w evaluates to 1 on the corresponding unit bivector.
    vectors[2:] = [2*w for w in vectors[2:]]
    return [list(map(str, sum((t*m for t, m in zip(z, vectors)), sp.zeros(4))))
            for z in sp.Matrix(eq).nullspace()]


def check(name, rows, expected=True):
    info = recognize(rows)
    print(name, json.dumps(info))
    assert info["in_scope"] and info["standard_AS4"] == expected
    assert info["dimensions"] == [1, 4, 6, 4, 1]
    assert "bad_flag_chart" in info
    a4 = degree_four(rows)
    assert (a4 == 35) == expected
    assert expected or a4 >= 36
    return info


def generic_rank(theta_zero):
    """ccir-family with delta=0 and theta*mu=0, over the fraction field.

    'x','y','z' stand for X,Y,C. The missing degree is the central D'.
    No division, random specialization, Gröbner basis or floating point step.
    """
    ring = sp.ZZ.poly_ring("theta", "mu", "eta", "ell", "m", "n", "r", "w")
    t, u, v, l, m, n, r, w = ring.gens
    if theta_zero:
        t = ring.zero
    else:
        u = ring.zero
    rels = [{"yz": 1, "zy": -1},
            {"yy": 1, "xz": u, "zx": u, "zz": v, "x": 2*l, "z": 2*n, "": r},
            {"xx": t, "zz": u, "x": 2*m, "z": 2*l, "": w}]

    def words(k):
        return map("".join, itertools.product("xyz", repeat=k))

    cols = {s: j for j, s in enumerate(
        s for k in range(4, -1, -1) for s in words(k))}
    rows = {}
    for size in range(2, -1, -1):
        for k in range(size+1):
            for left in words(k):
                for right in words(size-k):
                    for rel in rels:
                        rows[len(rows)] = {cols[left+a+right]: ring.convert(x)
                                           for a, x in rel.items() if x}
    assert (len(rows), len(cols)) == (102, 121)
    rank = 0
    while rows:
        counts = {}
        for row in rows.values():
            for j in row:
                counts[j] = counts.get(j, 0) + 1
        _, i0, j0 = min(((len(row)-1)*(counts[j]-1)*(5*len(x)-4), i, j)
                        for i, row in rows.items() for j, x in row.items())
        pivot = rows.pop(i0)
        z0 = pivot.pop(j0)
        assert z0
        rank += 1
        for i, row in list(rows.items()):
            if j0 not in row:
                continue
            mult = row.pop(j0)
            tmp = {j: x*z0 for j, x in row.items()}
            for j, x in pivot.items():
                tmp[j] = tmp.get(j, ring.zero) - mult*x
                if not tmp[j]:
                    del tmp[j]
            if tmp:
                rows[i] = tmp
            else:
                del rows[i]
    return rank


def degree_four(rows):
    mat = []
    for i in range(3):
        stride = 4**(2-i)
        for p in range(4**i):
            for q in range(stride):
                for rel in rows:
                    row = [0]*256
                    for j, x in enumerate(rel):
                        row[(16*p+j)*stride+q] = x
                    mat.append(row)
    return 256 - fmpq_mat(mat).rank()



def main():
    p, t = wedge(a, b), wedge(a, d)-wedge(b, c)
    # Independently start with the ten E-relations in Example ccir-negative.
    e = [prod(a, a), prod(b, b), prod(a, b), prod(b, a), sym(a, d),
         sym(b, c), prod(a, d)-prod(b, c), sym(c, d),
         2*sym(a, c)-prod(d, d), 2*sym(b, d)-prod(c, c)]
    mat = sp.Matrix(list(map(row, e)))
    neg = lift(prod(c, c)+sym(b, d), prod(d, d)+sym(a, c),
               [(p, 0, 0), (t, 0, 0)])
    assert mat.rank() == 10 and mat*sp.Matrix(neg).T == sp.zeros(10, 6)
    data = components([[str(v) for v in r] for r in mat.tolist()])
    for j, want in enumerate(["ca cc da db dc dd", "dcc dda ddc ddd", "dddd"], 2):
        words = list(map(''.join, itertools.product('abcd', repeat=j)))
        assert [words[k] for k in data[j][0]] == want.split()
    assert not any(sp.Matrix(neg)[:, [0, 1, 4, 5]])
    out = check("tangent/free", neg, False)
    assert out["pairing_determinants"] == ["-1/8", "-1/64", "-1/8"]
    assert out["bad_flag_chart"] == [0, 1]
    assert degree_four(neg) == 38
    # Basis change moving the bad flag outside the first chart.
    rev = [list(reversed(r)) for r in neg]
    assert check("reversed", rev, False)["bad_flag_chart"] != [0, 1]
    h, s = sym(a, b), sym(c, d)
    check("exterior", lift(h, s, [(sp.zeros(4), 1, 0), (sp.zeros(4), 0, 1)]))
    check("one central", lift(h, s, [(sp.zeros(4), 1, 0), (wedge(c, d), 0, 2)]))
    check("secant", lift(h, s, [(p, 2, 0), (wedge(c, d), 0, 2)]))
    hh, ss = 2*sym(a, c)+2*sym(b, d), prod(c, c)+prod(d, d)
    check("tangent/shifted", lift(hh, ss, [(p, -1, 0), (t, 0, -1)]))
    cuts = [(p, -1, 0), (wedge(a, c), 0, -1)]
    check("contained/PBW", lift(prod(b, b), prod(c, c), cuts))
    cuts = [(p, 0, 0), (wedge(a, c), 0, 0)]
    hh = prod(b, b)+2*sym(a, c)+2*sym(c, d)
    check("contained/central", lift(hh, prod(a, a)+prod(c, c), cuts))
    bad = lift(hh, prod(c, c)+2*sym(a, d), cuts)
    check("contained/square", bad, False)
    assert degree_four(bad) == 36
    other = lift(prod(b, b)+prod(c, c)+2*sym(a, d), prod(a, a)+2*sym(c, d), cuts)
    check("contained/mu zero", other, False)
    hh = prod(b, b)+prod(a, a)+2*sym(c, d)
    ss = 2*sym(a, c)
    check("contained/delta nonzero", lift(hh, ss, cuts))
    common = lift(sym(a, b), sym(a, c), cuts)
    assert not recognize(common)["in_scope"]
    assert not recognize([[int(i == j) for j in range(16)] for i in range(6)])["in_scope"]
    ranks = [generic_rank(branch) for branch in [True, False]]
    print("Polynomial matrices 102 x 121, ranks", ranks)
    assert ranks == [85, 85]
    print("PASS")


if __name__ == "__main__":
    main()
