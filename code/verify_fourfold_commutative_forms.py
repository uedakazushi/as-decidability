#!/usr/bin/env python3
"""Exact finite checks for the commutative-binary fourfold lift forms.

The completeness and arbitrary indexed-isomorphism arguments are proved in
papers/sections/fourfold-commutative-forms.tex. This script verifies universal
commutator/Pluecker equations, the four PBW overlaps modulo those equations,
point-locus elimination charts, and the rank-two isomorphism identities.
It does not replace the all-degrees Ore-extension theorem or the intrinsic
recovery of the three-line arrangement.

as-decidability, 2026-12-11 / v0.30.
"""

import argparse
import hashlib
import json
from pathlib import Path
from time import perf_counter

import sympy as sp

from verify_fourfold_frobenius_pbw import UniversalCubicRules
from verify_fourfold_binary_rigidity import add, scale
from verify_fourfold_lift_isomorphisms import tensor_change


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--certificate-json", type=Path)
    args = parser.parse_args()
    started = perf_counter()
    x, y = sp.symbols("x y")
    a, b, c, d, A, B, C, D = coeff = sp.symbols("a b c d A B C D")
    f, g, h, kappa, lam = sp.symbols("f g h kappa lambda")
    Dw = lambda v: sp.expand((a*x*x+b*y*y)*sp.diff(v, x)
                            +(c*x*x+d*y*y)*sp.diff(v, y))
    Dz = lambda v: sp.expand((A*x*x+B*y*y)*sp.diff(v, x)
                            +(C*x*x+D*y*y)*sp.diff(v, y))
    bracket = [sp.expand(Dw(Dz(v))-Dz(Dw(v))) for v in (x, y)]
    expected = [2*((B*c-C*b)*x*x*y+(A*b-B*a)*x*y*y+(B*d-D*b)*y**3),
                2*((C*a-A*c)*x**3+(D*c-C*d)*x*x*y+(C*b-B*c)*x*y*y)]
    assert bracket == list(map(sp.expand, expected))
    minors = [a*B-b*A, a*C-c*A, b*C-c*B, b*D-d*B, c*D-d*C]
    bracket_coefficients = [v/2 for p in bracket for v in sp.Poly(p, x, y).coeffs()]
    assert all(any(sp.expand(v-m) == 0 or sp.expand(v+m) == 0
                   for m in minors) for v in bracket_coefficients)
    assert all(any(sp.expand(v-m) == 0 or sp.expand(v+m) == 0
                   for v in bracket_coefficients) for m in minors)

    # Explicit localized certificates that the middle columns vanish when
    # the only potentially nonzero two-by-two minor is invertible.
    Delta = a*D-d*A
    assert sp.expand(Delta*b-a*minors[3]-d*minors[0]) == 0
    assert sp.expand(Delta*B-D*minors[0]-A*minors[3]) == 0
    assert sp.expand(Delta*c-a*minors[4]-d*minors[1]) == 0
    assert sp.expand(Delta*C-D*minors[1]-A*minors[4]) == 0

    rules = UniversalCubicRules()
    for position in (0, 1):
        rules.rules[position, (1, 0)] = {(0, 1): sp.Integer(1)}
        for pair, u, v in (((2, 0), a, b), ((2, 1), c, d),
                           ((3, 0), A, B), ((3, 1), C, D)):
            rules.rules[position, pair] = {pair[::-1]: sp.Integer(1),
                                           (0, 0): -u, (1, 1): -v}
        rules.rules[position, (3, 2)] = {(2, 3): sp.Integer(1),
                                        (0, 0): f, (0, 1): g, (1, 1): h}
    overlaps = ((2, 1, 0), (3, 1, 0), (3, 2, 0), (3, 2, 1))
    basis = sp.groebner(minors, *coeff, f, g, h, order="grevlex")
    residual_count = 0
    for word in overlaps:
        residual = add(rules.normal_polynomial(rules.step(word, 0)),
                       scale(rules.normal_polynomial(rules.step(word, 1)), -1))
        for value in residual.values():
            assert basis.reduce(sp.expand(value))[1] == 0
            residual_count += 1

    rank_two = {a: 1, b: 0, c: 0, d: 0, A: 0, B: 0, C: 0, D: 1}
    assert sp.expand((f*x*x+g*x*y+h*y*y-Dz(h*y)+Dw(-f*x)).subs(rank_two)) == g*x*y

    # Bilinear left-point equations, normalized charts a != 0 / b != 0.
    p, q, r, s, P, Q, R, S = sp.symbols("p q r s P Q R S")
    equations = [p*Q-q*P, p*R-r*P-p*P, q*S-s*Q-q*Q,
                 p*S-s*P, q*R-r*Q, s*R-r*S-kappa*p*Q]
    generic = {P: p, Q: q, R: r, S: s}
    assert sp.expand(equations[1].subs(generic)) == -p*p
    first_chart = {q: 0, P: p, Q: 0, R: r+p, S: s}
    assert [sp.expand(eq.subs(first_chart)) for eq in equations] == [0, 0, 0, 0, 0, p*s]
    second_chart = {p: 0, P: 0, Q: q, R: r, S: s+q}
    assert [sp.expand(eq.subs(second_chart)) for eq in equations] == [0, 0, 0, 0, 0, -q*r]
    middle_chart = {p: 0, q: 0, P: 0, Q: 0, R: r, S: s}
    assert all(sp.expand(eq.subs(middle_chart)) == 0 for eq in equations)

    # Rank-two isomorphism maps are checked in the target quadratic quotient.
    target_rules = {(1, 0): {(0, 1): 1},
                    (2, 0): {(0, 2): 1, (0, 0): -1},
                    (3, 1): {(1, 3): 1, (1, 1): -1},
                    (3, 0): {(0, 3): 1}, (2, 1): {(1, 2): 1},
                    (3, 2): {(2, 3): 1, (0, 1): lam}}
    def reduce_quadratic(poly):
        return add(*[scale(target_rules.get(word, {word: 1}), value)
                     for word, value in poly.items()])
    source = [{(0, 1): 1, (1, 0): -1},
              {(0, 3): 1, (3, 0): -1}, {(1, 2): 1, (2, 1): -1},
              {(0, 2): 1, (2, 0): -1, (0, 0): -1},
              {(1, 3): 1, (3, 1): -1, (1, 1): -1},
              {(3, 2): 1, (2, 3): -1, (0, 1): -kappa}]
    aa, bb, pp, qq = sp.symbols("scale_x scale_y shear_w shear_z")
    matrix = sp.Matrix([[aa, 0, pp, 0], [0, bb, 0, qq],
                        [0, 0, aa, 0], [0, 0, 0, bb]])
    images = [reduce_quadratic(tensor_change(rel, matrix, matrix)) for rel in source]
    assert images[:5] == [{}]*5
    assert images[5] == {(0, 1): aa*bb*(lam-kappa)} or sp.expand(
        images[5][(0, 1)]-aa*bb*(lam-kappa)) == 0
    swap = sp.Matrix([[0, 1, 0, 0], [1, 0, 0, 0],
                      [0, 0, 0, 1], [0, 0, 1, 0]])
    swap_images = [reduce_quadratic(tensor_change(rel, swap, swap)) for rel in source]
    assert swap_images[:5] == [{}]*5
    assert sp.expand(swap_images[5][(0, 1)]+lam+kappa) == 0

    certificate = {"version": "0.30", "coefficient_field": "QQ(parameters)",
                   "commuting_conditions": [str(v) for v in minors],
                   "rank_two_localized_certificates": 4,
                   "pbw_overlaps": 4, "reduced_coefficients": residual_count,
                   "left_point_charts": 3,
                   "rank_two_isomorphism": "lambda = kappa or lambda = -kappa",
                   "limitations": "Intrinsic completeness and all-degrees AS statements use the paper proofs."}
    canonical = json.dumps(certificate, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
    checksum = hashlib.sha256(canonical.encode()).hexdigest()
    if args.certificate_json:
        args.certificate_json.parent.mkdir(parents=True, exist_ok=True)
        args.certificate_json.write_text(json.dumps(certificate, ensure_ascii=False, indent=2)+"\n")
    print(f"PASS: commutative fourfold forms; 5 minors, 4 overlaps, 3 point charts; {perf_counter()-started:.3f}s")
    print("canonical SHA256:", checksum)


if __name__ == "__main__":
    main()
