#!/usr/bin/env python3
"""Exact low-degree identities for nonsymmetric fourfold-line lifts.

This checks the finite identities used in fns-inner-derivations and
fns-noncommutative-collapse, and the coefficient equations for the stated
indexed isomorphisms. The all-degree proof and recovery of intrinsic
subspaces from point loci remain mathematical arguments in the paper.
"""

from functools import lru_cache

import sympy as sp


def clean(p):
    return {w: sp.factor(c) for w, c in p.items() if sp.factor(c) != 0}


def add(*polynomials):
    out = {}
    for p in polynomials:
        for w, c in p.items():
            out[w] = out.get(w, 0) + c
    return clean(out)


def scale(c, p):
    return clean({w: c * d for w, d in p.items()})


def free_mul(p, r):
    out = {}
    for w, c in p.items():
        for v, d in r.items():
            out[w + v] = out.get(w + v, 0) + c * d
    return clean(out)


def algebra(kind, q=None):
    # u<v<w<z.  The last two letters are independent central variables.
    replacement = {"uv": q} if kind == "quantum" else {"uv": 1, "uu": 1}

    @lru_cache(None)
    def word_nf(w):
        for i in range(len(w) - 1):
            left, right = w[i : i + 2]
            if "uvwz".index(left) <= "uvwz".index(right):
                continue
            pair = left + right
            rewrite = replacement if pair == "vu" else {right + left: 1}
            out = {}
            for middle, coefficient in rewrite.items():
                for term, c in word_nf(w[:i] + middle + w[i + 2 :]).items():
                    out[term] = out.get(term, 0) + coefficient * c
            return clean(out)
        return {w: sp.Integer(1)}

    def nf(p):
        return add(*(scale(c, word_nf(w)) for w, c in p.items()))

    def mul(p, r):
        return nf(free_mul(p, r))

    return nf, mul


def comm(p, r, mul):
    return add(mul(p, r), scale(-1, mul(r, p)))


def derive(p, values):
    result = {}
    for w, c in p.items():
        for i, letter in enumerate(w):
            for replacement, d in values[letter].items():
                new = w[:i] + replacement + w[i + 1 :]
                result[new] = result.get(new, 0) + c * d
    return clean(result)


def coefficients(p, words):
    assert set(p).issubset(words)
    return sp.Matrix([sp.factor(p.get(w, 0)) for w in words])


def equal_matrix(left, right):
    return left.shape == right.shape and all(sp.expand(a-b) == 0 for a, b in zip(left, right))


def main():
    q = sp.symbols("q", nonzero=True)
    a, b, c, d, e, f = sp.symbols("a b c d e f")
    h0, h1, h2 = sp.symbols("h0 h1 h2")
    u, v, w, z = ({letter: sp.Integer(1)} for letter in "uvwz")
    du = {"uu": a, "uv": b, "vv": c}
    dv = {"uu": d, "uv": e, "vv": f}
    words = ["uuu", "uuv", "uvv", "vvv"]
    h = {"uu": h0, "uv": h1, "vv": h2}

    nq, mq = algebra("quantum", q)
    qder = coefficients(nq(derive({"vu": 1, "uv": -q}, {"u": du, "v": dv})), words)
    assert equal_matrix(qder, sp.Matrix([(1-q)*d, q*(q-1)*a, q*(q-1)*f, (1-q)*c]))
    ell = {"u": e/(q-1), "v": b/(1-q)}
    assert comm(u, ell, mq) == {"uv": b}
    assert comm(v, ell, mq) == {"uv": e}
    qcent = coefficients(comm(h, u, mq), words).col_join(coefficients(comm(h, v, mq), words))
    qmatrix = qcent.jacobian([h0, h1, h2])
    # A displayed nonzero minor proves absence of a quadratic center for q²!=1.
    qminor = sp.factor(qmatrix.extract([1, 2, 5], [0, 1, 2]).det())
    assert qminor == -(q-1)**3 * (q+1)**2

    nj, mj = algebra("jordan")
    jder = coefficients(nj(derive({"vu": 1, "uv": -1, "uu": -1}, {"u": du, "v": dv})), words)
    assert equal_matrix(jder, sp.Matrix([-b-2*c+e+2*f, -b-2*c+2*f, -2*c, 0]))
    assert all(x == 0 for x in jder.subs({b: 2*f, c: 0, e: 0}))
    assert jder.subs({b: 0, e: 0}).jacobian([c, f]).rank() == 2
    jell = {"u": d, "v": -a}
    assert comm(u, jell, mj) == {"uu": a}
    assert comm(v, jell, mj) == {"uu": d}
    jcent = coefficients(comm(h, u, mj), words).col_join(coefficients(comm(h, v, mj), words))
    assert jcent.jacobian([h0, h1, h2]).rank() == 3

    # Direct substitution into the target tensor product checks the shear sign.
    pw, tw, pz, tz = sp.symbols("pw tw pz tz")
    lw, lz = {"u": pw, "v": tw}, {"u": pz, "v": tz}
    assert comm(lz, lw, free_mul) == scale(pz*tw-tz*pw, comm(u, v, free_mul))
    for mul in (mq, mj):
        old_w, old_z = add(w, lw), add(z, lz)
        curvature = comm(old_z, old_w, mul)
        assert curvature == comm(lz, lw, mul)
        assert not comm(add(old_z, scale(-1, lz)), add(old_w, scale(-1, lw)), mul)
        for gen in (u, v):
            assert comm(gen, old_w, mul) == comm(gen, lw, mul)

    # Quantum relation under x=u+v, y=u-v, before reducing by any relation.
    x, y = add(u, v), add(u, scale(-1, v))
    rhs = add(
        scale((1-q)/4, add(free_mul(x, x), scale(-1, free_mul(y, y)))),
        scale((1+q)/4, comm(x, y, free_mul)),
    )
    assert rhs == {"vu": 1, "uv": -q}

    # Pure binary part of an arbitrary constant change of basis.
    qp = sp.symbols("qp", nonzero=True)
    np, mp = algebra("quantum", qp)
    A, B, C, D = sp.symbols("A B C D")
    pu, pv = {"u": A, "v": B}, {"u": C, "v": D}
    rel = add(mp(pv, pu), scale(-q, mp(pu, pv)))
    assert equal_matrix(coefficients(rel, ["uu", "uv", "vv"]), sp.Matrix([
        (1-q)*A*C, A*D*(qp-q)+B*C*(1-q*qp), (1-q)*B*D
    ]))

    # Adjacent indexed shears: a n_{i+1}=n_i a on both generators.
    p0, p1, t0, t1 = sp.symbols("p0 p1 t0 t1")
    n0, n1 = {"u": p0, "v": t0}, {"u": p1, "v": t1}
    shear = coefficients(add(mp(u, n1), scale(-1, mp(n0, u))), ["uu", "uv", "vv"])
    shear = shear.col_join(coefficients(add(mp(v, n1), scale(-1, mp(n0, v))), ["uu", "uv", "vv"]))
    smat = shear.jacobian([p0, p1, t0, t1])
    assert sp.factor(smat.extract([0, 1, 4, 5], range(4)).det()) == -(qp-1)**2

    # Jordan graded automorphisms with an arbitrary central linear shift of v.
    aa, bb, cc, nn, mm = sp.symbols("aa bb cc nn mm")
    ju, jv = {"u": aa}, {"u": bb, "v": cc, "w": nn, "z": mm}
    jrel = add(comm(jv, ju, mj), scale(-1, mj(ju, ju)))
    assert jrel == clean({"uu": aa*(cc-aa)})
    print("PASS: quantum and restricted Jordan derivations, quadratic centers, shear curvature,")
    print("      quotient coordinates, quantum parameter isomorphisms, indexed shears, Jordan maps.")
    print("Scope: exact finite polynomial identities; all-degree and intrinsic-recovery proofs are in the paper.")


if __name__ == "__main__":
    main()
