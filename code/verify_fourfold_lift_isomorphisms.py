#!/usr/bin/env python3
"""Exact one-period and isomorphism certificates for the alternating AS family.

All parameters are indeterminates over QQ.  The calculation checks tensor
identities and universal normal forms, not a sample of parameter values.
The intrinsic recovery of U and the completeness of the indexed-isomorphism
classification are proved in fourfold-lift-isomorphisms.tex.

as-decidability, 2026-12-11 / v0.29.
"""

import argparse
from collections import defaultdict
from functools import lru_cache
import hashlib
from itertools import product
import json
from pathlib import Path
from time import perf_counter

import sympy as sp


def clean(poly):
    return {word: sp.expand(coefficient) for word, coefficient in poly.items()
            if sp.expand(coefficient) != 0}


def add(*polynomials):
    result = defaultdict(lambda: sp.Integer(0))
    for poly in polynomials:
        for word, coefficient in poly.items():
            result[word] += coefficient
    return clean(result)


def scale(poly, scalar):
    return clean({word: scalar*coefficient for word, coefficient in poly.items()})


def concatenate(left, right):
    result = defaultdict(lambda: sp.Integer(0))
    for a, x in left.items():
        for b, y in right.items():
            result[a+b] += x*y
    return clean(result)


def commutator(left, right):
    return add(concatenate(left, right), scale(concatenate(right, left), -1))


def tensor_change(poly, left, right):
    """Matrices have the images of the ordered generators as columns."""
    result = defaultdict(lambda: sp.Integer(0))
    for (a, b), coefficient in poly.items():
        for c, e in product(range(left.rows), range(right.rows)):
            result[c, e] += coefficient*left[c, a]*right[e, b]
    return clean(result)


def relations(d, eta, parity, model):
    if model == 'A':
        signs = (1, -1, -1, -1, -1)
        last = {(3, 2): 1, (2, 3): -1,
                (0, 0): d, (1, 1): -d, (0, 1): 4*parity*eta}
    else:
        assert model == 'B'
        signs = (-1, 1, 1, -1, -1)
        last = {(3, 2): 1, (2, 3): -1,
                (0, 0): -d, (1, 1): -d, (0, 1): 4*eta}
    pairs = [((1, 0), (0, 1)), ((2, 0), (0, 2)),
             ((3, 0), (0, 3)), ((2, 1), (1, 2)),
             ((3, 1), (1, 3))]
    return [{a: 1, b: sign} for (a, b), sign in zip(pairs, signs)] + [last]


def rules(d, eta, parity, model):
    result = {}
    for relation in relations(d, eta, parity, model):
        leading = next(iter(relation))
        assert relation[leading] == 1
        result[leading] = {word: -coefficient
                           for word, coefficient in relation.items()
                           if word != leading}
    return result


def normalizer(rewrite_rules):
    @lru_cache(None)
    def word_nf(word):
        for position in range(len(word)-1):
            pair = word[position:position+2]
            if pair in rewrite_rules:
                result = {}
                for replacement, coefficient in rewrite_rules[pair].items():
                    new_word = word[:position]+replacement+word[position+2:]
                    result = add(result, scale(word_nf(new_word), coefficient))
                return result
        return {word: sp.Integer(1)}

    def nf(poly):
        return add(*(scale(word_nf(word), coefficient)
                     for word, coefficient in poly.items()))
    return nf


def rewrite_once(word, position, rewrite_rules):
    pair = word[position:position+2]
    return {word[:position]+replacement+word[position+2:]: coefficient
            for replacement, coefficient in rewrite_rules[pair].items()}


def one_period_certificate():
    d, eta = sp.symbols('d eta')
    nf = normalizer(rules(d, eta, 1, 'B'))
    q0, q1 = {(0, 0): 1, (1, 1): 1}, {(0, 1): -4}
    for parity in (1, -1):
        left = sp.diag(parity, 1, 1, 1)
        right = sp.diag(-parity, 1, 1, 1)
        for relation in relations(d, eta, parity, 'A'):
            assert nf(tensor_change(relation, left, right)) == {}
        assert nf(tensor_change(q0, left, right)) == {(0, 0): -1, (1, 1): 1}
        assert nf(tensor_change(q1, left, right)) == {(0, 1): -4*parity}
    matrix = sp.Matrix([[relation.get((a, b), 0)
                         for a, b in product(range(4), repeat=2)]
                        for relation in relations(d, eta, 1, 'B')])
    assert matrix.rank() == 6
    rewrite_rules = rules(d, eta, 1, 'B')
    overlaps = []
    for word in product(range(4), repeat=3):
        if word[:2] in rewrite_rules and word[1:] in rewrite_rules:
            residual = add(nf(rewrite_once(word, 0, rewrite_rules)),
                           scale(nf(rewrite_once(word, 1, rewrite_rules)), -1))
            assert residual == {}
            overlaps.append(''.join('uvwz'[letter] for letter in word))
    assert len(overlaps) == 4
    return {'parities': [1, -1], 'relation_rank': 6,
            'graded_pbw_overlaps': overlaps,
            'cut_images': ['v^2-u^2', '-4*(-1)^i*u*v']}


def general_inner_derivation_certificate():
    alpha, gamma, beta = sp.symbols('alpha gamma beta')
    bw, dw, bz, dz = sp.symbols('b_w d_w b_z d_z')
    half = sp.Rational(1, 2)
    curvature = bw*dz-bz*dw
    u, v, w, z = ({(i,): sp.Integer(1)} for i in range(4))
    ell_w = add(scale(u, -half*dw), scale(v, half*bw))
    ell_z = add(scale(u, -half*dz), scale(v, half*bz))
    wp, zp = add(w, scale(ell_w, -1)), add(z, scale(ell_z, -1))
    target_rules = {(1, 0): {(0, 1): 1},
                    (2, 0): {(0, 2): -1}, (3, 0): {(0, 3): -1},
                    (2, 1): {(1, 2): 1}, (3, 1): {(1, 3): 1},
                    (3, 2): {(2, 3): 1, (0, 0): -alpha,
                             (1, 1): gamma, (0, 1): beta}}
    target_nf = normalizer(target_rules)
    for parity in (1, -1):
        original_relations = [
            {(1, 0): 1, (0, 1): 1},
            {(2, 0): 1, (0, 2): -1, (0, 1): bw},
            {(3, 0): 1, (0, 3): -1, (0, 1): bz},
            {(2, 1): 1, (1, 2): -1, (0, 1): dw},
            {(3, 1): 1, (1, 3): -1, (0, 1): dz},
            {(3, 2): 1, (2, 3): -1, (0, 0): -alpha,
             (1, 1): -gamma, (0, 1): half*curvature-parity*beta}]
        original_rules = {}
        for relation in original_relations:
            leading = next(iter(relation))
            original_rules[leading] = {word: -c for word, c in relation.items()
                                      if word != leading}
        original_nf = normalizer(original_rules)
        for ell, b, d in ((ell_w, bw, dw), (ell_z, bz, dz)):
            assert original_nf(commutator(u, ell)) == {(0, 1): b}
            assert original_nf(commutator(v, ell)) == {(0, 1): d}
        for a in (u, v):
            for s in (wp, zp):
                assert original_nf(commutator(a, s)) == {}
        assert original_nf(commutator(ell_z, ell_w)) == clean({(0, 1): -half*curvature})
        assert original_nf(commutator(zp, wp)) == {
            (0, 0): alpha, (1, 1): gamma, (0, 1): parity*beta}
        F = {(0, 0): alpha, (1, 1): gamma,
             (0, 1): -half*curvature+parity*beta}
        F_next = {(0, 0): alpha, (1, 1): gamma,
                  (0, 1): -half*curvature-parity*beta}
        assert original_nf(add(concatenate(F, u), scale(concatenate(u, F_next), -1))) \
            == clean({(0, 0, 1): curvature})
        assert original_nf(add(concatenate(F, v), scale(concatenate(v, F_next), -1))) \
            == clean({(0, 1, 1): -curvature})
        # The original w,z map to w',z' plus the shifted linear correction.
        def change(sign):
            return sp.Matrix([[sign, 0, -sign*half*dw, -sign*half*dz],
                              [0, 1, half*bw, half*bz],
                              [0, 0, 1, 0], [0, 0, 0, 1]])
        for relation in original_relations:
            assert target_nf(tensor_change(relation, change(parity), change(-parity))) == {}
    return {'parities': [1, -1], 'mixed_derivations': 'inner',
            'linear_correction': 'ell_s=-d_s*u/2+b_s*v/2',
            'commutator_correction': '[ell_z,ell_w]=-(b_w*d_z-b_z*d_w)*u*v/2',
            'graded_curvature': '-alpha*u^2+gamma*v^2+beta*u*v',
            'all_six_transformed_relations': True}


def point_locus_certificate():
    a, b, c, e, d, eta, parity = sp.symbols('a b c e d eta parity')
    matrix = sp.Matrix([[b, a, 0, 0],
                        [-c, 0, a, 0], [0, -c, b, 0],
                        [-e, 0, 0, a], [0, -e, 0, b],
                        [d*a, -d*b+4*parity*eta*a, e, -c]])
    f = d*(a*a-b*b)+4*parity*eta*a*b
    assert (matrix*sp.Matrix([a, b, c, e])
            -sp.Matrix([2*a*b, 0, 0, 0, 0, f])).applyfunc(sp.expand) == sp.zeros(6, 1)
    binary = matrix[[0, 5], [0, 1]]
    determinant = sp.expand(binary.det())
    assert determinant == sp.expand(-d*(a*a+b*b)+4*parity*eta*a*b)
    # On the chart c=1, the two w-relations give A=a*C, B=b*C.
    # The z-relations then say a*(E-e*C)=b*(E-e*C)=0, and the
    # last relation says E-e*C=f*C.  A nonzero right point has C!=0.
    C, E = sp.symbols('C E')
    substituted = matrix.subs(c, 1)*sp.Matrix([a*C, b*C, C, E])
    assert (substituted-sp.Matrix([2*a*b*C, 0, 0,
                                  a*(E-e*C), b*(E-e*C), f*C+e*C-E])
            ).applyfunc(sp.expand) == sp.zeros(6, 1)
    # a*f=b*f=0 forces f^2=0, so f=0 over the ground field.
    assert sp.expand(f*f-(d*a+4*parity*eta*b)*(a*f)+d*b*(b*f)) == 0
    assert sp.expand(f.subs(d, 0)-4*parity*eta*a*b) == 0
    assert determinant.subs({d: 0, eta: 0}) == 0
    return {'left_matrix_shape': list(matrix.shape),
            'binary_determinant': str(determinant),
            'strata': ['line plus one or two points',
                       'two planes', 'two planes plus a line'],
            'scope': 'closed-point sets; multiplicities not asserted'}


def shear_and_binary_certificate():
    p, q, pp, qq = sp.symbols('p q pp qq')
    # In k<u,v>/(vu+uv), u*n_next-n*u and v*n_next-n*v.
    equations = sp.Matrix([pp-p, qq+q, -pp-p, qq-q])
    coefficient_matrix = equations.jacobian([p, q, pp, qq])
    assert coefficient_matrix.rank() == 4
    assert abs(coefficient_matrix.det()) == 4
    a, b, c, e = sp.symbols('a b c e')
    P = sp.Matrix([[a, b], [c, e]])
    image = tensor_change({(0, 1): 1, (1, 0): 1}, P, P)
    assert image == {(0, 0): 2*a*b, (0, 1): a*e+b*c,
                     (1, 0): a*e+b*c, (1, 1): 2*c*e}
    return {'shear_matrix_rank': 4, 'shear_matrix_determinant': int(coefficient_matrix.det()),
            'binary_congruence_conditions': ['a*b=0', 'c*e=0', 'a*e-b*c!=0'],
            'conclusion': 'invertible binary changes are diagonal or antidiagonal'}


def parameter_certificate():
    d, eta, dp, etap, a, b = sp.symbols('d eta dp etap a b')
    m00, m01, m10, m11 = sp.symbols('m00 m01 m10 m11')
    M = sp.Matrix([[m00, m01], [m10, m11]])
    determinant = sp.expand(M.det())
    for parity in (1, -1):
        target_nf = normalizer(rules(dp, etap, parity, 'A'))
        for antidiagonal in (False, True):
            P = sp.Matrix([[0, b], [a, 0]]) if antidiagonal else sp.diag(a, b)
            change = sp.diag(P, M)
            images = [target_nf(tensor_change(relation, change, change))
                      for relation in relations(d, eta, parity, 'A')]
            assert images[:5] == [{}]*5
            expected = ({(0, 0): -d*b*b-determinant*dp,
                         (1, 1): d*a*a+determinant*dp,
                         (0, 1): -4*parity*(eta*a*b+determinant*etap)}
                        if antidiagonal else
                        {(0, 0): d*a*a-determinant*dp,
                         (1, 1): -d*b*b+determinant*dp,
                         (0, 1): 4*parity*(eta*a*b-determinant*etap)})
            assert images[-1] == clean(expected)
    # The sufficient maps are usual graded B-isomorphisms as well.
    for sign in (1, -1):
        change = sp.diag(1, sign, d/dp, 1)
        target_nf = normalizer(rules(dp, sign*eta*dp/d, 1, 'B'))
        for relation in relations(d, eta, 1, 'B'):
            assert all(sp.cancel(c) == 0 for c in
                       target_nf(tensor_change(relation, change, change)).values())
    change = sp.diag(1, 1, eta/etap, 1)
    target_nf = normalizer(rules(0, etap, 1, 'B'))
    for relation in relations(0, eta, 1, 'B'):
        assert all(sp.cancel(c) == 0 for c in
                   target_nf(tensor_change(relation, change, change)).values())
    return {'parities': [1, -1], 'binary_forms': ['diagonal', 'antidiagonal'],
            'generic_invariant': 'eta^2/d^2',
            'zero_d_classes': ['eta!=0', 'eta=0'],
            'nonzero_parameter_class_label': '[d^2:eta^2]',
            'graded_sufficiency': True}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, help='optional JSON certificate path')
    args = parser.parse_args()
    started = perf_counter()
    result = {'status': 'PASS', 'version': 'v0.29',
              'one_period': one_period_certificate(),
              'general_inner_derivation': general_inner_derivation_certificate(),
              'left_point_loci': point_locus_certificate(),
              'shear_and_binary': shear_and_binary_certificate(),
              'parameter_changes': parameter_certificate(),
              'source_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    result['elapsed_seconds'] = round(perf_counter()-started, 3)
    text = json.dumps(result, ensure_ascii=False, indent=2)
    if args.output is not None:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(text+'\n', encoding='utf-8')
    print(text)


if __name__ == '__main__':
    main()
