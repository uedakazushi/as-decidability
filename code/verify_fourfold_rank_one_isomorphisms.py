#!/usr/bin/env python3
"""Exact coefficient checks for indexed rigidity of binary differential Ore lifts.

All checks use indeterminates over QQ.  The complete geometric/algebraic
exhaustion of adjacent hyperplane pairs and the exclusion of a different Ore
base are proved in fourfold-rank-one-isomorphisms.tex.  These checks certify
the identities used there; they are not a formal proof of that exhaustion.

as-decidability, 2026-12-11 / v0.31.
"""

import argparse
from itertools import combinations_with_replacement
import hashlib
import json
from pathlib import Path

import sympy as sp

from verify_fourfold_lift_isomorphisms import (
    add, concatenate, normalizer, scale,
)


def data():
    a, b, c, d, f, g, h = sp.symbols('a b c d f g h')
    D = [{(0, 0): a, (1, 1): b},
         {(0, 0): c, (1, 1): d},
         {(0, 0): f, (0, 1): g, (1, 1): h}]
    rules = {(1, 0): {(0, 1): 1}, (2, 0): {(0, 2): 1},
             (2, 1): {(1, 2): 1}}
    for i in range(3):
        rules[3, i] = add({(i, 3): 1}, scale(D[i], -1))
    return D, normalizer(rules)


def linear(coefficients):
    return {(i,): coefficient for i, coefficient in enumerate(coefficients)
            if coefficient != 0}


def symmetric_degree_two_certificate():
    _, nf = data()
    basis = list(combinations_with_replacement(range(4), 2))
    columns = []
    for i, j in basis:
        q = nf({(i, i): 1}) if i == j else nf({(i, j): sp.Rational(1, 2),
                                              (j, i): sp.Rational(1, 2)})
        columns.append([q.get(word, 0) for word in basis])
    matrix = sp.Matrix.hstack(*(sp.Matrix(column) for column in columns))
    assert matrix.det() == 1
    return {'symmetric_product_matrix_shape': [10, 10],
            'determinant': 1, 'specialization_independent': True}


def adjacent_hyperplane_certificate():
    D, nf = data()
    pa = sp.symbols('pa0:3')
    pb = sp.symbols('pb0:3')
    qa = sp.symbols('qa0:3')
    qb = sp.symbols('qb0:3')
    la, lb, ma, mb = sp.symbols('lambda_a lambda_b mu_a mu_b')
    fa, fb = linear((*pa, la)), linear((*pb, lb))
    ga, gb = linear((*qa, ma)), linear((*qb, mb))
    r = nf(add(concatenate(fa, gb), scale(concatenate(fb, ga), -1)))
    assert r.get((3, 3), 0) == la*mb-lb*ma
    for i in range(3):
        assert r.get((i, 3), 0) == sp.expand(pa[i]*mb+la*qb[i]-pb[i]*ma-lb*qa[i])
    # Normalize lambda=mu.  On ker(lambda), both maps have the same image t;
    # the complementary images are w+p and w+p-v.
    p = linear((*sp.symbols('p0:3'), 0))
    v = linear((*sp.symbols('v0:3'), 0))
    w = {(3,): 1}
    residuals = []
    for i in range(3):
        t = {(i,): 1}
        residual = nf(add(concatenate(t, add(w, p, scale(v, -1))),
                          scale(concatenate(add(w, p), t), -1)))
        expected = nf(add(D[i], scale(concatenate(v, t), -1)))
        assert add(residual, scale(expected, -1)) == {}
        residuals.append(residual)
    vx, vy = sp.symbols('v0 v1')
    assert residuals[0].get((0, 1), 0) == -vy
    assert residuals[1].get((0, 1), 0) == -vx
    return {'w_squared_coefficient': 'lambda_a*mu_b-lambda_b*mu_a',
            'three_mixed_coefficients_verified': True,
            'alternative_pair_condition': 'D(t)=v*t',
            'binary_eigenplane_xy_coefficients': ['-v1', '-v0']}


def radial_certificate():
    x, y, z = sp.symbols('x y z')
    p, q, L = sp.symbols('p q L', nonzero=True)
    r, C = sp.symbols('r C')
    s = L*(x-p*y/q)
    t = (x/p+y/q)/2
    f0 = sp.expand(s*t)
    P, Q, F = p*f0, q*f0, C*s*s+r*s*t
    directional = lambda f: sp.expand(p*sp.diff(f, x)+q*sp.diff(f, y)+r*sp.diff(f, z))
    derivation = lambda f: sp.expand(P*sp.diff(f, x)+Q*sp.diff(f, y)+F*sp.diff(f, z))
    assert sp.expand(f0).coeff(x, 1).coeff(y, 1) == 0
    assert directional(s) == 0
    assert directional(t) == 1
    assert sp.simplify(directional(P)-p*s) == 0
    assert sp.simplify(directional(Q)-q*s) == 0
    assert sp.simplify(directional(F)-r*s) == 0
    assert sp.simplify(derivation(s)) == 0
    assert sp.simplify(derivation(t)-s*t) == 0
    z0 = z-r*t
    assert sp.simplify(derivation(z0)-C*s*s) == 0
    s0, t0, z00 = sp.symbols('s t z0')
    shifted = [-s0*s0, 0, C*s0*s0-s0*z00]
    assert sp.gcd(shifted[0], shifted[2]) == s0
    coefficient_matrix = sp.Matrix([[-1, C], [0, -1], [0, 0]])
    assert coefficient_matrix[:2, :].det() == 1
    # Invertible binary bases have relatively prime squares, in contrast to
    # the nonzero common linear factor above.  The exact contradiction is
    # invariant under every linear change of the binary support.
    return {'nonzero_shift_candidate': 'D(s)=0, D(t)=s*t, D(z0)=C*s^2',
            'shifted_derivation': ['-s^2', '0', 'C*s^2-s*z0'],
            'restricted_image_constant_minor': 1,
            'restricted_image_gcd': 's',
            'genericity': 'p*q*L nonzero only; C and r unrestricted polynomial identities'}


def position_variation_certificate():
    D, nf = data()
    a, an = sp.symbols('a a_next')
    b = linear((*sp.symbols('b0:3'), 0))
    bn = linear((*sp.symbols('bn0:3'), 0))
    w = {(3,): 1}
    for i in range(3):
        k = {(i,): 1}
        r = nf(add(concatenate(k, add(scale(w, an), bn)),
                   scale(concatenate(add(scale(w, a), b), k), -1)))
        expected = nf(add({(i, 3): an-a}, scale(D[i], a),
                          concatenate(k, add(bn, scale(b, -1)))))
        assert add(r, scale(expected, -1)) == {}
    return {'identity': '(a_next-a)*k*w+a*D(k)+k*(b_next-b)',
            'all_three_generators_checked': True,
            'remaining_variation': 'b_i=b_0+i*eta, producing eta*Euler'}


def central_base_certificate():
    f20, f11, f02, a, b, c, d = sp.symbols('f20 f11 f02 a b c d')
    F = {(0, 0): f20, (0, 1): f11, (1, 1): f02}
    rules = {(1, 0): {(0, 1): 1}, (2, 0): {(0, 2): 1},
             (2, 1): {(1, 2): 1}, (3, 0): {(0, 3): 1},
             (3, 1): {(1, 3): 1},
             (3, 2): add({(2, 3): 1}, scale(F, -1))}
    nf = normalizer(rules)
    v = linear((*sp.symbols('v0:2'), a, b))
    w = linear((*sp.symbols('w0:2'), c, d))
    commutator = nf(add(concatenate(v, w), scale(concatenate(w, v), -1)))
    assert add(commutator, scale(F, -(a*d-b*c))) == {}
    return {'active_GL2_commutator_multiplier': 'a*d-b*c',
            'central_shears_free': True, 'SL2_preserves_F': True}


def finite_orbit_certificate():
    D, nf = data()
    G = sp.Matrix(3, 3, sp.symbols('g0:9'))
    scale_w = sp.symbols('scale_w')
    b = linear((*sp.symbols('shift0:3'), 0))
    images = [linear(tuple(G[:, i])+(0,)) for i in range(3)]
    image_w = add({(3,): scale_w}, b)
    for i, image in enumerate(images):
        commutator = nf(add(concatenate(image, image_w),
                            scale(concatenate(image_w, image), -1)))
        expected = scale(add(*(scale(D[j], G[j, i]) for j in range(3))), scale_w)
        assert add(commutator, scale(expected, -1)) == {}
    return {'coefficient_equation_shape': [6, 3], 'equation_count': 18,
            'condition': 'Sym^2(G)*D=scale_w*D_prime*G',
            'invertibility': 'aux*scale_w*det(G)-1=0',
            'base_shift_does_not_change_derivation': True}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--certificate-json', type=Path)
    args = parser.parse_args()
    result = {'version': 'v0.31', 'status': 'PASS',
              'symmetric_degree_two': symmetric_degree_two_certificate(),
              'adjacent_hyperplanes': adjacent_hyperplane_certificate(),
              'radial_shift': radial_certificate(),
              'position_variation': position_variation_certificate(),
              'central_base': central_base_certificate(),
              'finite_orbit': finite_orbit_certificate()}
    canonical = json.dumps(result, sort_keys=True, separators=(',', ':'), ensure_ascii=False)
    result['sha256'] = hashlib.sha256(canonical.encode()).hexdigest()
    if args.certificate_json:
        args.certificate_json.parent.mkdir(parents=True, exist_ok=True)
        args.certificate_json.write_text(json.dumps(result, indent=2, ensure_ascii=False)+'\n')
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == '__main__':
    main()
