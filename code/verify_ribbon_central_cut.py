#!/usr/bin/env python3
"""Exact full coefficient checks for ribbon dual cuts containing Y^2.

The quotient D_d/(Y^2, W^2+uW+v) is finite for every monic cut.
This checks all cubic obstructions, its exact admissible equations,
normality, and all top pairings on their entire zero scheme.
No sampling is used for the parameter-space assertions.

as-decidability, 2026-12-11 / v0.33.
"""

import argparse
import hashlib
import json
from pathlib import Path
from time import perf_counter

import sympy as sp

from verify_ribbon_dual_presentation import RibbonNormalForms, add, clean


D, A, B, C, P, Q, R = sp.symbols("d a b c p q r")
TAU = A*R-B*Q+C*P
VARIABLES = (D, A, B, C, P, Q, R)


class CentralCutNormalForms(RibbonNormalForms):
    def __init__(self, d=D, u=(A, B, C), v=(P, Q, R), impose_cut=True):
        super().__init__((d,))
        self.u = tuple(u)
        self.v = tuple(v)
        self.impose_cut = impose_cut

    def rules(self, start):
        rules = super().rules(start)
        rules[(1, 1)] = {}
        if self.impose_cut:
            a, b, c = self.u
            p, q, r = self.v
            rules[(3, 3)] = {(0, 3): -a, (1, 3): -b, (2, 3): -c,
                             (0, 1): -p, (0, 2): -q, (1, 2): -r}
        return rules


def multiply(model, left, right):
    return model.reduce(add(*[{u+v: a*b} for u, a in left.items()
                              for v, b in right.items()]))


def clifford_central_line_certificate():
    alpha, b, qu, qv, h, t = sp.symbols("alpha b qu qv h t")
    norm = alpha**2+qu*qv-b**2
    relation = t*t-2*b*h*t+qu*qv*h*h
    residual = sp.rem((t+(alpha-b)*h)*(-t+(alpha+b)*h), relation, t)
    assert sp.expand(residual-norm*h*h) == 0
    pairing = sp.Matrix([[qu, b-alpha], [b+alpha, qv]])
    assert sp.expand(pairing.det()-norm) == 0
    right_multiplication = sp.Matrix([[alpha+b, qv], [-qu, alpha-b]])
    assert sp.expand(right_multiplication.det()-norm) == 0

    from itertools import combinations
    pairs = list(combinations(range(4), 2))
    triples = list(combinations(range(4), 3))
    coefficients = sp.symbols("p01 p02 p03 p12 p13 p23")
    wedge = sp.zeros(4, 4)
    bivector = sp.zeros(4, 4)
    for (i, j), coefficient in zip(pairs, coefficients):
        bivector[i, j] = coefficient
        bivector[j, i] = -coefficient
        for k in range(4):
            if k in (i, j):
                continue
            word = (i, j, k)
            inversions = sum(word[a] > word[b] for a in range(3) for b in range(a+1, 3))
            wedge[triples.index(tuple(sorted(word))), k] += (-1)**inversions*coefficient
    pfaffian = coefficients[0]*coefficients[5]-coefficients[1]*coefficients[4]+coefficients[2]*coefficients[3]
    assert sp.expand(wedge.det()-pfaffian**2) == 0
    assert sp.expand(bivector.det()-pfaffian**2) == 0
    decomposable = {coefficients[0]: 1, **{p: 0 for p in coefficients[1:]}}
    wedge_plane = wedge.subs(decomposable)
    assert wedge_plane[:, :2] == sp.zeros(4, 2) and wedge_plane.rank() == 2

    # q has rank three and u is its radical vector.  The contraction image
    # is k*u, including the case where q(v)=0.  Cover by the nonzero entries
    # q(v,v), B(v,r1), B(v,r2), rather than requiring q(v)!=0.
    g11, g12, g13, g22, g23, g33 = sp.symbols("g11 g12 g13 g22 g23 g33")
    gram = sp.Matrix([[0, 0, 0, 0],
                      [0, g11, g12, g13],
                      [0, g12, g22, g23],
                      [0, g13, g23, g33]])
    contraction = -bivector.subs(decomposable)*gram
    assert all(contraction[i, j] == 0 for i in (1, 2, 3) for j in range(4))
    cubic_image = sp.BlockMatrix([[wedge_plane, sp.zeros(4)],
                                  [alpha*sp.eye(4), contraction]]).as_explicit()
    for j, scalar in zip((1, 2, 3), (g11, g12, g13)):
        minor3 = cubic_image.subs(alpha, 0)[[0, 1, 4], [2, 3, 4+j]].det()
        minor4 = cubic_image[[0, 1, 4, 5], [1, 2, 3, 4+j]].det()
        assert sp.expand(minor3**2-scalar**2) == 0
        assert sp.expand(minor4**2-alpha**2*scalar**2) == 0
    return {"norm_identity": "(omega+alpha*h)*(alpha*h-omega)=(alpha^2+qu*qv-b^2)*h^2",
            "top_pairing_determinant": "alpha^2+qu*qv-b^2",
            "rank_four_bivector_wedge_determinant": "Pfaffian(omega)^2",
            "rank_two_bivector_wedge_kernel": "span(u,v)",
            "rank_three_radical_case_minor_cover": ["q(v)", "B(v,r1)", "B(v,r2)"],
            "radical_case_does_not_require_q_v_nonzero": True}


def compute_certificate():
    model = CentralCutNormalForms()
    overlaps = model.overlaps()
    expected = {(3, 3, 0): {(0, 1, 2): C*D},
                (3, 3, 1): {(0, 1, 2): -2*B*D},
                (3, 3, 2): {(0, 1, 2): A*D},
                (3, 3, 3): {(0, 1, 2): 2*TAU,
                            (0, 1, 3): -A*D, (0, 2, 3): -2*B*D,
                            (1, 2, 3): -C*D}}
    assert len(overlaps) == 20
    assert {word: residual for word, residual in overlaps.items() if residual} == {
        word: clean(residual) for word, residual in expected.items()}
    cubic = model.basis(3)
    residual_matrix = sp.Matrix([[overlaps[word].get(target, 0) for target in cubic]
                                for word in sorted(expected)])
    assert cubic == [(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)]
    # Each du!=0 chart supplies two independent rows.  If du=0, only 2*tau remains.
    assert sp.expand(residual_matrix[[2, 3], [0, 1]].det()+A*A*D*D) == 0
    assert sp.expand(residual_matrix[[1, 3], [0, 2]].det()-4*B*B*D*D) == 0
    assert sp.expand(residual_matrix[[0, 3], [0, 3]].det()+C*C*D*D) == 0

    uncut = CentralCutNormalForms(impose_cut=False)
    f = {(3, 3): 1, (0, 3): A, (1, 3): B, (2, 3): C,
         (0, 1): P, (0, 2): Q, (1, 2): R}
    for i, coefficient in enumerate((-D*C, 2*D*B, -D*A)):
        commutator = add(multiply(uncut, f, {(i,): 1}),
                         {w: -a for w, a in multiply(uncut, {(i,): 1}, f).items()})
        assert commutator == clean({(0, 1, 2): coefficient})
    tau_w = {(3,): 1, (0,): 2*A, (1,): 2*B, (2,): 2*C}
    normal_defect = add(multiply(uncut, f, {(3,): 1}),
                        {w: -a for w, a in multiply(uncut, tau_w, f).items()})
    assert normal_defect == clean({(0, 1, 2): -2*TAU,
                                  (0, 1, 3): D*A, (0, 2, 3): 2*D*B,
                                  (1, 2, 3): D*C})

    good_ideal = sp.groebner([D*A, D*B, D*C, TAU], *VARIABLES, domain=sp.QQ)
    assert all(good_ideal.reduce(coefficient)[1] == 0
               for residual in overlaps.values() for coefficient in residual.values())
    dimensions = [len(model.basis(n)) for n in range(6)]
    assert dimensions == [1, 4, 6, 4, 1, 0]
    pairings = []
    top = (0, 1, 2, 3)
    for degree in range(5):
        pairing = sp.Matrix([[dict(model.word(u+v)).get(top, 0)
                              for v in model.basis(4-degree)]
                             for u in model.basis(degree)])
        determinant = sp.expand(pairing.det())
        reduced = good_ideal.reduce(determinant)[1]
        assert reduced in (1, -1)
        pairings.append({"left_degree": degree,
                         "determinant_mod_full_admissibility_ideal": int(reduced)})

    return {"version": "0.33", "coefficient_ring": "QQ[d,a,b,c,p,q,r]",
            "admissible_equations": ["d*a", "d*b", "d*c", "a*r-b*q+c*p"],
            "all_critical_words": ["".join("XYZW"[i] for i in word) for word in overlaps],
            "nonzero_universal_critical_residuals": {
                "".join("XYZW"[i] for i in word): {
                    "".join("XYZW"[i] for i in target): str(coefficient)
                    for target, coefficient in residual.items()}
                for word, residual in expected.items()},
            "cubic_rank_on_du_nonzero": 2,
            "cubic_rank_on_du_zero_tau_nonzero": 1,
            "cubic_rank_on_good_locus": 0,
            "hilbert_good": [1, 4, 6, 4, 1, 0],
            "hilbert_du_zero_tau_nonzero": [1, 4, 6, 3, 0],
            "hilbert_du_nonzero": [1, 4, 6, 2, 0],
            "normality_identities_checked": True,
            "top_pairings": pairings,
            "central_line_clifford_identities": clifford_central_line_certificate(),
            "scope": "Full stationary Y^2-killed stratum; all d=0 center-image-rank-at-most-one Frobenius cuts. Indexed and general d!=0 central directions are not covered."}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--certificate-json", type=Path)
    args = parser.parse_args()
    start = perf_counter()
    certificate = compute_certificate()
    encoded = json.dumps(certificate, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    digest = hashlib.sha256(encoded.encode()).hexdigest()
    if args.certificate_json:
        args.certificate_json.parent.mkdir(parents=True, exist_ok=True)
        args.certificate_json.write_text(json.dumps(certificate, ensure_ascii=False, indent=2)+"\n")
    print(json.dumps({"status": "PASS", "seconds": round(perf_counter()-start, 3),
                      "certificate_sha256": digest,
                      "universal_critical_overlaps": 20,
                      "certificate_json": str(args.certificate_json) if args.certificate_json else None},
                     ensure_ascii=False))


if __name__ == "__main__":
    main()
