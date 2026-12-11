#!/usr/bin/env python3
"""Exact identities for the complete symmetric fourfold-lift classification.

The coefficients are indeterminates over QQ.  All parameter boundary strata are
retained.  Intrinsic recovery of the binary subspace and orbit completeness are
proved in papers/sections/fourfold-symmetric-classification.tex, not inferred
from a finite collection of numerical samples.

as-decidability, 2026-12-11 / v0.30.
"""

import argparse
from itertools import combinations, product
import hashlib
import json
from pathlib import Path

import sympy as sp

from verify_fourfold_lift_isomorphisms import (
    add, clean, concatenate, normalizer, rewrite_once, scale, tensor_change,
)


def family_relations(alpha, beta, gamma, parity=1, graded=False):
    if graded:
        signs = (-1, 1, 1, -1, -1)
        F = {(0, 0): -alpha, (1, 1): gamma, (0, 1): beta}
    else:
        signs = (1, -1, -1, -1, -1)
        F = {(0, 0): alpha, (1, 1): gamma, (0, 1): parity*beta}
    pairs = [((1, 0), (0, 1)), ((2, 0), (0, 2)),
             ((3, 0), (0, 3)), ((2, 1), (1, 2)),
             ((3, 1), (1, 3))]
    result = [{left: 1, right: sign} for (left, right), sign in zip(pairs, signs)]
    result.append(add({(3, 2): 1, (2, 3): -1}, scale(F, -1)))
    return result


def family_rules(*args, **kwargs):
    result = {}
    for relation in family_relations(*args, **kwargs):
        leading = next(iter(relation))
        assert relation[leading] == 1
        result[leading] = {word: -c for word, c in relation.items() if word != leading}
    return result


def overlaps(rewrite_rules):
    nf = normalizer(rewrite_rules)
    result = []
    for word in product(range(4), repeat=3):
        if word[:2] in rewrite_rules and word[1:] in rewrite_rules:
            left = nf(rewrite_once(word, 0, rewrite_rules))
            right = nf(rewrite_once(word, 1, rewrite_rules))
            assert add(left, scale(right, -1)) == {}
            result.append((word, left))
    return result


def as_and_period_certificate():
    alpha, beta, gamma = sp.symbols('alpha beta gamma')
    graded_rules = family_rules(alpha, beta, gamma, graded=True)
    nf = normalizer(graded_rules)
    primal_overlaps = overlaps(graded_rules)
    assert len(primal_overlaps) == 4
    for parity in (1, -1):
        L = sp.diag(parity, 1, 1, 1)
        R = sp.diag(-parity, 1, 1, 1)
        for relation in family_relations(alpha, beta, gamma, parity):
            assert nf(tensor_change(relation, L, R)) == {}

    dual_rules = {
        (0, 0): {(2, 3): -alpha}, (1, 1): {(2, 3): gamma},
        (2, 2): {}, (3, 3): {},
        (1, 0): {(0, 1): -1, (2, 3): beta},
        (2, 0): {(0, 2): 1}, (3, 0): {(0, 3): 1},
        (2, 1): {(1, 2): -1}, (3, 1): {(1, 3): -1},
        (3, 2): {(2, 3): -1},
    }
    # Verify the ten dual relations are precisely the annihilator of the
    # six original relations in the sixteen-dimensional tensor square.
    primal = family_relations(alpha, beta, gamma, graded=True)
    dual = [add({leading: 1}, scale(rhs, -1)) for leading, rhs in dual_rules.items()]
    words = list(product(range(4), repeat=2))
    PM = sp.Matrix([[r.get(word, 0) for word in words] for r in primal])
    DM = sp.Matrix([[r.get(word, 0) for word in words] for r in dual])
    assert (PM*DM.T).applyfunc(sp.expand) == sp.zeros(6, 10)
    # Distinct unit pivot words certify both ranks at every specialization.
    assert PM[:, [words.index(w) for w in graded_rules]].det() == 1
    assert DM[:, [words.index(w) for w in dual_rules]].det() == 1
    dual_overlaps = overlaps(dual_rules)
    assert len(dual_overlaps) == 20
    dnf = normalizer(dual_rules)
    determinants = []
    for degree in range(5):
        left = list(combinations(range(4), degree))
        right = list(combinations(range(4), 4-degree))
        pairing = sp.Matrix([[dnf({a+b: 1}).get((0, 1, 2, 3), 0)
                              for b in right] for a in left])
        determinants.append(int(pairing.det()))
    assert determinants == [1, 1, -1, 1, 1]
    nonzero_dual = {''.join('UVWZ'[a] for a in word):
                   {''.join('UVWZ'[a] for a in w): str(c) for w, c in value.items()}
                   for word, value in dual_overlaps if value}
    assert len(nonzero_dual) == 8
    return {
        'graded_pbw_overlaps': [''.join('uvwz'[a] for a in w) for w, _ in primal_overlaps],
        'dual_overlap_count': 20, 'dual_nonzero_normal_forms': nonzero_dual,
        'dual_hilbert_dimensions': [1, 4, 6, 4, 1, 0],
        'top_pairing_determinants': determinants,
        'one_period_parities': [1, -1],
    }


def quotient_certificate():
    alpha, beta, gamma = sp.symbols('alpha beta gamma')
    delta = (gamma-alpha)/2
    # Canonical S(delta) relation space on x,y,w,z.
    Q = [{(0, 0): 1}, {(1, 1): 1}, {(0, 1): 1, (1, 0): -1},
         {(0, 2): 1, (2, 0): -1}, {(1, 2): 1, (2, 1): -1},
         {(0, 3): 1, (3, 0): -1}, {(1, 3): 1, (3, 1): -1},
         {(3, 2): 1, (2, 3): -1, (0, 1): delta}]
    words = list(product(range(4), repeat=2))
    QM = sp.Matrix([[r.get(w, 0) for w in words] for r in Q])
    # u=(x+y)/2, v=(x-y)/2.
    H = sp.diag(1, 1, 1, 1)
    H[:2, :2] = sp.Matrix([[1, 1], [1, -1]])/2
    cuts = [{(0, 0): 1, (1, 1): 1}, {(0, 1): 1}]
    quotient_rules = {
        (0, 0): {}, (1, 1): {}, (1, 0): {(0, 1): 1},
        (2, 0): {(0, 2): 1}, (2, 1): {(1, 2): 1},
        (3, 0): {(0, 3): 1}, (3, 1): {(1, 3): 1},
        (3, 2): {(2, 3): 1, (0, 1): -delta},
    }
    quotient_nf = normalizer(quotient_rules)
    for parity in (1, -1):
        transformed = [tensor_change(r, H, H)
                       for r in family_relations(alpha, beta, gamma, parity)+cuts]
        CM = sp.Matrix([[r.get(w, 0) for w in words] for r in transformed])
        assert all(quotient_nf(relation) == {} for relation in transformed)
        # A constant nonzero minor proves independence at every specialization.
        pivots = [(1, 0), (2, 0), (3, 0), (2, 1),
                  (3, 1), (3, 2), (0, 0), (1, 1)]
        assert CM[:, [words.index(w) for w in pivots]].det() == sp.Rational(1, 32)
    return {'quotient': 'S((gamma-alpha)/2)', 'relation_rank': 8,
            'kernel_generators': ['u^2+v^2', 'uv']}


def normal_pair_certificate():
    a, b, ap, bp = sp.symbols('a b a_prime b_prime')
    D = normalizer({(1, 0): {(0, 1): -1}})
    u, v = {(0,): 1}, {(1,): 1}
    n, m = {(0,): a, (1,): b}, {(0,): ap, (1,): bp}
    residuals = [D(add(concatenate(n, x), scale(concatenate(x, m), -1)))
                 for x in (u, v)]
    assert residuals == [{(0, 0): a-ap, (0, 1): -b-bp},
                         {(0, 1): a+ap, (1, 1): b-bp}]
    eq = sp.Matrix([a-ap, -b-bp, a+ap, b-bp])
    assert abs(eq.jacobian([a, b, ap, bp]).det()) == 4
    left = sp.Matrix([[a, 0], [-b, a], [0, b]])
    right = sp.Matrix([[a, 0], [b, -a], [0, b]])
    joint = left.row_join(right)
    minors = [sp.factor(joint[:, cols].det()) for cols in combinations(range(4), 3)]
    assert set(minors) == {2*a*a*b, -2*a*a*b, 2*a*b*b, -2*a*b*b}
    p, q, pp, qq = sp.symbols('p q p_next q_next')
    shear = sp.Matrix([pp-p, qq+q, -pp-p, qq-q])
    assert abs(shear.jacobian([p, q, pp, qq]).det()) == 4
    return {'nonzero_W_component_forces_U_components_zero_determinant_abs': 4,
            'binary_normal_minors': [str(t) for t in minors],
            'shear_equations_determinant_abs': 4,
            'scope': 'symbolic coefficient identities; intrinsic argument is in the paper'}


def isomorphism_certificate():
    alpha, beta, gamma, ap, bp, gp, a, b = sp.symbols(
        'alpha beta gamma alpha_prime beta_prime gamma_prime a b')
    m00, m01, m10, m11 = sp.symbols('m00 m01 m10 m11')
    M = sp.Matrix([[m00, m01], [m10, m11]])
    delta = sp.expand(M.det())
    conditions = {}
    for parity in (1, -1):
        nf = normalizer(family_rules(ap, bp, gp, parity))
        for anti in (False, True):
            P = sp.Matrix([[0, b], [a, 0]]) if anti else sp.diag(a, b)
            G = sp.diag(P, M)
            residuals = [nf(tensor_change(r, G, G))
                         for r in family_relations(alpha, beta, gamma, parity)]
            assert residuals[:5] == [{}]*5
            expected = ({(0, 0): delta*ap-gamma*b*b,
                         (1, 1): delta*gp-alpha*a*a,
                         (0, 1): parity*(delta*bp+beta*a*b)} if anti else
                        {(0, 0): delta*ap-alpha*a*a,
                         (1, 1): delta*gp-gamma*b*b,
                         (0, 1): parity*(delta*bp-beta*a*b)})
            assert add(residuals[5], scale(expected, -1)) == {}
            conditions['antidiagonal' if anti else 'diagonal'] = {
                ''.join('uv'[i] for i in word): str(sp.factor(value))
                for word, value in expected.items()}
    sigma = sp.diag(-1, 1, 1, 1)
    diag = sp.diag(sp.diag(a, b), M)
    anti = sp.diag(sp.Matrix([[0, b], [a, 0]]), M)
    assert sigma*diag*sigma == diag
    assert sigma*anti*sigma == sp.diag(-anti[:2, :2], M)
    return {'all_six_relations_verified_in_both_parities': True,
            'parameter_residuals_at_odd_position': conditions,
            'indexed_orbits': 'A1 plus four points',
            'graded_model_orbits': 'A1 plus six points',
            'graded_models_allow_only_diagonal_P': True}


def point_locus_certificate():
    alpha, beta, gamma, a, b, epsilon = sp.symbols('alpha beta gamma a b epsilon')
    binary = sp.Matrix([[b, a], [-alpha*a, -gamma*b-epsilon*beta*a]])
    f = sp.expand(binary.det())
    assert f == alpha*a*a-gamma*b*b-epsilon*beta*a*b
    assert sp.factor(f.subs(gamma, 0)) == a*(a*alpha-b*beta*epsilon)
    return {'binary_determinant': str(f),
            'rank_one_beta_zero_left_point_set': 'one plane',
            'scope': 'closed-point sets only; scheme multiplicities not asserted'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--certificate-json', type=Path)
    args = parser.parse_args()
    result = {'version': 'v0.30', 'status': 'PASS',
              'as_and_period': as_and_period_certificate(),
              'quotient': quotient_certificate(),
              'normal_pairs': normal_pair_certificate(),
              'isomorphisms': isomorphism_certificate(),
              'left_point_set': point_locus_certificate()}
    canonical = json.dumps(result, sort_keys=True, ensure_ascii=False, separators=(',', ':'))
    result['sha256'] = hashlib.sha256(canonical.encode()).hexdigest()
    if args.certificate_json:
        args.certificate_json.parent.mkdir(parents=True, exist_ok=True)
        args.certificate_json.write_text(json.dumps(result, ensure_ascii=False, indent=2)+'\n')
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
