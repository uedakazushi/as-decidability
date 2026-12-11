#!/usr/bin/env python3
"""Universal exact certificates for nonzero stationary ribbon central cuts.

Checks polynomial identities, cubic minors and positive top pairings, including
the exceptional central line. Completeness of the Clifford and SO(3) reductions
is proved in ribbon-nonzero-cut.tex; no finite sampling or formal-proof claim.
as-decidability, 2026-12-12 / v0.34.
"""

import argparse
from collections import defaultdict
import hashlib
import json
from pathlib import Path
from time import perf_counter

import sympy as sp

from verify_ribbon_dual_presentation import RibbonNormalForms, add, clean, matrix


def product(left, right):
    answer = defaultdict(lambda: sp.Integer(0))
    for u, a in left.items():
        for v, b in right.items():
            answer[u+v] += a*b
    return clean(answer)


def scale(polynomial, coefficient):
    return clean({word: coefficient*value for word, value in polynomial.items()})


class CentralLine:
    """PBW coordinates for D_1/(W^2-kappa Y^2), valid for every kappa."""

    def __init__(self, kappa):
        self.kappa = kappa
        self.model = RibbonNormalForms((1,))

    def basis(self, degree):
        return [word for word in self.model.basis(degree) if word.count(3) <= 1]

    def reduce(self, polynomial):
        answer = defaultdict(lambda: sp.Integer(0))
        for word, value in self.model.reduce(polynomial).items():
            power, parity = divmod(word.count(3), 2)
            normal = ((0,)*word.count(0)+(1,)*(word.count(1)+2*power)
                      +(2,)*word.count(2)+(3,)*parity)
            answer[normal] += value*self.kappa**power
        return clean(answer)

    def coordinates(self, polynomial, degree):
        reduced = self.reduce(polynomial)
        return sp.Matrix([reduced.get(word, 0) for word in self.basis(degree)])

    def cubic_matrix(self, f):
        columns = []
        for left in (False, True):
            for i in range(4):
                x = {(i,): 1}
                columns.append(self.coordinates(product(x, f) if left
                                                 else product(f, x), 3))
        return sp.Matrix.hstack(*columns)

    def ideal_matrix(self, f, degree):
        columns = []
        for a in range(degree-1):
            for u in self.basis(a):
                for v in self.basis(degree-2-a):
                    columns.append(self.coordinates(
                        {u+word+v: value for word, value in f.items()}, degree))
        return sp.Matrix.hstack(*columns)


def check_covariants():
    d, a, b, c, alpha = sp.symbols("d a b c alpha")
    model = RibbonNormalForms((d,))
    h, w = {(1, 1): 1}, {(3,): 1}
    omega = {(1, 1, 1): 1, (0, 1, 2): -2}
    phis = [{(0, 1): 1}, {(0, 2): 2, (1, 1): 1}, {(1, 2): 1}]
    for i, phi in enumerate(phis):
        assert not model.reduce(add(product(omega, {(i,): 1}),
                                    scale(product(h, phi), -1)))
        assert not model.reduce(add(product(w, phi), scale(product(phi, w), -1)))
    phia = add(*(scale(phi, coefficient)
                 for phi, coefficient in zip(phis, (a, b, c))))
    f = add(scale(h, alpha), phia)
    companion = add(scale(h, alpha), scale(phia, -1))
    norm = alpha*alpha-b*b+a*c
    assert not model.reduce(add(product(f, companion), scale(product(h, h), -norm)))
    # Numerator of K=W+d Omega/(2h): tests need no division or exceptional case.
    knum = add(scale(product(h, w), 2), scale(omega, d))
    for i in range(3):
        x = {(i,): 1}
        assert not model.reduce(add(product(knum, x), product(x, knum)))
    assert not model.reduce(add(product(knum, knum),
                                scale(product(product(h, h), {(3, 3): 1}), -4),
                                scale(product(product(h, h), h), d*d)))
    return {"Omega_u_equals_h_phi_u": True,
            "W_commutes_with_P_even_quadratics": True,
            "pure_norm": str(norm), "localized_Clifford_identities": True}


def check_cubic_charts(line):
    alpha, p, q, b, c = sp.symbols("alpha p q b c")
    half = sp.Rational(1, 2)
    fy = {(0, 1): -p, (0, 2): 1, (1, 1): alpha+half, (1, 2): q, (1, 3): 1}
    my = line.cubic_matrix(fy)
    rows = [1, 2, 3, 7]
    pivot = my.extract(rows, range(4))
    assert pivot.det() == -1
    residual = my[:, 4:]-my[:, :4]*pivot.inv()*my.extract(rows, range(4, 8))
    expected = sp.zeros(8, 4)
    expected[0, 3] = p*(2*alpha+1)
    expected[4, :] = sp.Matrix([[q, 2*alpha, p, -2*p*q]])
    expected[5, 3] = q*(2*alpha-1)
    expected[6, 3] = 2*alpha
    assert (residual-expected).applyfunc(sp.expand) == sp.zeros(8, 4)
    fx = {(0, 3): 1, (0, 1): b+half, (0, 2): c, (1, 1): alpha+c/2}
    mx = line.cubic_matrix(fx)
    rr = [0, 1, 2, 3, 6]
    minus = sp.factor(mx.extract(rr, [0, 1, 2, 3, 6]).det())
    plus = sp.factor(mx.extract(rr, [1, 2, 4, 6, 7]).det())
    assert sp.expand(minus+(alpha-c/2)**2) == 0
    assert sp.expand(plus-(alpha+c/2)**2) == 0
    assert mx.subs({alpha: 0, c: 0, b: 0,
                    line.kappa: sp.Rational(1, 4)}).rank() == 3
    f = {(0, 3): 1, (0, 1): b+half}
    y, w, hx, xyw = {(1,): 1}, {(3,): 1}, {(0, 1, 1): 1}, {(0, 1, 3): 1}
    assert line.reduce(product(f, y)) == add(scale(xyw, -1), scale(hx, b-half))
    assert line.reduce(product(y, f)) == add(scale(xyw, -1), scale(hx, -b-half))
    f0 = {(0, 3): 1, (0, 1): half}
    assert not line.reduce(add(product(f0, w), scale(product(f0, y), half),
                               scale(hx, -(line.kappa-sp.Rational(1, 4)))))
    return {"nonisotropic_pivot_minor": -1,
            "nonisotropic_rank_four_conditions": ["alpha=0", "p=0", "q=0"],
            "isotropic_five_minors": [str(minus), str(plus)],
            "isotropic_exception_cubic_rank": 3}


def check_positive_pairings(line):
    kappa, half = line.kappa, sp.Rational(1, 2)
    f = {(1, 3): 1, (0, 2): 1, (1, 1): half}
    assert not line.reduce(add(product(f, f),
                               {(1, 1, 1, 1): kappa-sp.Rational(1, 4)}))
    for i, sign in enumerate((1, -1, 1, -1)):
        x = {(i,): 1}
        assert not line.reduce(add(product(f, x), scale(product(x, f), -sign)))
    top_values = sp.Matrix([[0, 1, 0, -half, 0, 0, -1, 0]])
    i4 = line.ideal_matrix(f, 4)
    assert top_values*i4 == sp.zeros(1, i4.cols)
    assert i4.rank() == 7
    assert i4.subs(kappa, sp.Rational(1, 4)).rank() == 4
    bases = {1: line.basis(1),
             2: [(0, 1), (0, 2), (0, 3), (1, 1), (1, 2), (2, 3)],
             3: [(0, 1, 1), (1, 1, 1), (1, 1, 2), (1, 1, 3)]}
    determinants = []
    for n in (1, 2, 3):
        pairing = sp.Matrix([[(top_values*line.coordinates({u+v: 1}, 4))[0]
                              for v in bases[4-n]] for u in bases[n]])
        determinants.append(sp.factor(pairing.det()))
    assert determinants == [-1, -(4*kappa-1)**2/16, -1]
    alpha = sp.Symbol("alpha")
    p3 = [(0, 1, 1), (0, 1, 2), (1, 1, 1), (1, 1, 2)]
    u1 = [(0,), (1,), (2,)]
    pure = [({(1, 1): 1}, [(0, 1), (0, 2), (1, 2)], [0, 1, 0, 0], 1),
            ({(1, 1): 1, (0, 1): 1}, [(0, 1), (0, 2), (1, 2)], [0, 1, 0, -1], 1),
            ({(0, 2): 2, (1, 1): alpha+1}, [(0, 1), (1, 1), (1, 2)],
             [0, (alpha+1)/2, 1, 0], -(alpha*alpha-1)/4)]
    pure_dets = []
    for cut, u2, values, expected in pure:
        def top(polynomial):
            reduced = line.model.reduce(polynomial)
            return sp.expand(sum(reduced.get(word, 0)*value
                                 for word, value in zip(p3, values)))
        assert all(top(product(cut, {word: 1})) == 0
                   and top(product({word: 1}, cut)) == 0 for word in u1)
        ds = []
        for left, right in ((u1, u2), (u2, u1)):
            pairing = sp.Matrix([[top({u+v: 1}) for v in right] for u in left])
            determinant = sp.factor(pairing.det())
            assert sp.expand(determinant-expected) == 0
            ds.append(str(determinant))
        pure_dets.append(ds)
    return {"mixed_normalizer": [1, -1, 1, -1],
            "mixed_top_pairing_determinants": list(map(str, determinants)),
            "mixed_exception_degree_four_dimension": 4,
            "pure_top_pairing_determinants": pure_dets}


def check_primal_family(line):
    kappa = line.kappa
    primal = [{(0, 3): 1, (3, 0): -1}, {(2, 3): 1, (3, 2): -1},
              {(0, 1): 1, (1, 0): -1, (0, 3): -1},
              {(1, 2): 1, (2, 1): -1, (2, 3): -1},
              {(0, 2): 1, (2, 0): -1, (1, 3): -1, (3, 1): -1},
              {(0, 2): 1, (2, 0): 1, (1, 1): -2, (3, 3): -2*kappa}]
    dual = line.model.relations()+[{(3, 3): 1, (1, 1): -kappa},
                                   {(1, 3): 1, (0, 2): 1, (1, 1): sp.Rational(1, 2)}]
    pm, dm = matrix(primal), matrix(dual)
    assert pm.rank() == 6 and dm.rank() == 10
    assert pm*dm.T == sp.zeros(6, 10)
    central = sp.Matrix([[relation.get((j, i), 0)-relation.get((i, j), 0)
                         for j in range(4)] for i in range(4) for relation in dual])
    rows = list(central.T.rref()[1])
    determinant = central[rows, :].det()
    assert len(rows) == 4 and determinant != 0 and not determinant.free_symbols
    return {"primal_quadratic_orthogonality": True, "degree_one_center_dimension": 0,
            "central_constraint_minor_rows_zero_based": rows,
            "central_constraint_minor": int(determinant)}


def compute_certificate():
    line = CentralLine(sp.Symbol("kappa"))
    assert [len(line.basis(n)) for n in range(6)] == [1, 4, 7, 8, 8, 8]
    return {"version": "0.34", "date": "2026-12-12",
            "coefficient_ring": "QQ[d,kappa,alpha,a,b,c,p,q]",
            "covariants": check_covariants(), "mixed_cubic_charts": check_cubic_charts(line),
            "positive_pairings": check_positive_pairings(line),
            "primal_mixed_family": check_primal_family(line),
            "scope": "Universal polynomial identities and finite matrices; completeness and all-degree recognition are proved in ribbon-nonzero-cut.tex."}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--certificate-json", type=Path)
    args = parser.parse_args()
    start = perf_counter()
    certificate = compute_certificate()
    canonical = json.dumps(certificate, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    digest = hashlib.sha256(canonical.encode()).hexdigest()
    if args.certificate_json:
        args.certificate_json.parent.mkdir(parents=True, exist_ok=True)
        args.certificate_json.write_text(json.dumps(certificate, ensure_ascii=False, indent=2)+"\n")
    print(json.dumps({"status": "PASS", "seconds": round(perf_counter()-start, 3),
                      "certificate_sha256": digest, "certificate": certificate},
                     ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
