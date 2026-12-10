#!/usr/bin/env python3
"""Explicit two-parameter same-completion tensor and quadratic normal pencil.

The rational tensor has U=[[u,2],[3,5]], V=[[2,3],[5,7]], and
S'=S=[[t,1],[5,3]].  Its only input pole is 3*t-5.  This module gives
polynomial word representatives of the two normal families, normalized
to recover verify_klein_normal_pencil.normal_families(t) at u=1.

The standalone verification checks identities over QQ(u,t), not their
specialization on a particular open subset and not all-degree AS
regularity.  Specialization-safe path charts are constructed separately.

as-decidability, 2026-12-11 / v0.21.
"""

from itertools import product

import sympy as sp

import verify_indexed_klein_certificate as point
import verify_klein_normal_pencil as normal


def bivariate_tensor():
    """Return ((u,t), tensor), ordered by lexicographic four-letter words."""
    u, t = sp.symbols('u t')
    first = sp.Matrix([[u, 2], [3, 5]])
    second = sp.Matrix([[2, 3], [5, 7]])
    completion = sp.Matrix([[t, 1], [5, 3]])
    x, y = point.cross_blocks(first, second)
    thick = completion.row_join(x).col_join(
        y.row_join(y*completion.inv()*x))
    blocks = [thick, thick.T]

    def thin(i, j):
        return first[i, j-2] if i < 2 else second[i-2, j]

    def coefficient(i, j, k, ell):
        if i ^ j ^ k ^ ell:
            return sp.Integer(0)
        h = i ^ j
        return sp.cancel(blocks[h][i, k] if h < 2
                         else thin(i, j)*thin(k, ell ^ 1))

    tensor = sp.Matrix([coefficient(*word) for word in product(range(4), repeat=4)])
    return (u, t), tensor


def normal_families(u, t):
    """Return the two four-periodic polynomial quadratic normal families."""
    first = [
        {(1, 3): -42*(5*t-2*u), (2, 0): -42*(2*t-u),
         (3, 1): -14*(21*t-25*u)},
        {(1, 3): 203*u, (2, 0): 21*u*(2*t-u), (3, 1): -21*u},
        {(1, 2): -42*(5*t-2*u), (2, 1): -42*(2*t-u),
         (3, 0): -14*(21*t-25*u)},
        {(1, 2): -58*u, (2, 1): -166*u, (3, 0): 2*u*(21*t-25*u)},
    ]
    second = [
        {(1, 2): 45*(5*t-2*u), (2, 1): 75*(3*t-4),
         (3, 0): 15*(25*t-14)},
        {(1, 2): -174, (2, 1): 18*(7-5*u), (3, 0): -6*(25*t-14)},
        {(1, 3): 45*(5*t-2*u), (2, 0): 75*(3*t-4),
         (3, 1): 15*(25*t-14)},
        {(1, 3): 290, (2, 0): -50*(3*t-4), (3, 1): 30*(10-3*u)},
    ]
    return [[{word: sp.sympify(value) for word, value in component.items()}
             for component in family] for family in (first, second)]


def saturated_normal_families(u, t):
    """Replace q0 by the polynomial representative of 5*q0/u.

    At positions 0 and 2, the ambient relation of the relevant color is
    r=2*u*a+10*b+4*c+14*d, in the displayed lexicographic order.  The
    exact polynomial identity u*q0_saturated=5*q0+21*(5*t-2*u)*r
    proves equality of the generic quotient ideals.  Odd positions
    satisfy u*q0_saturated=5*q0 as word forms.  Thus the vanishing of
    the original representative at u=0 is a normalization artifact.
    This method does not alone assert AS regularity on that divisor.
    """
    first = [
        {(0, 2): 42*(5*t-2*u), (2, 0): 42, (3, 1): 1162},
        {(1, 3): 1015, (2, 0): 105*(2*t-u), (3, 1): -105},
        {(0, 3): 42*(5*t-2*u), (2, 1): 42, (3, 0): 1162},
        {(1, 2): -290, (2, 1): -830, (3, 0): 10*(21*t-25*u)},
    ]
    return [[{word: sp.sympify(value) for word, value in component.items()}
             for component in first], normal_families(u, t)[1]]


def verify_saturation_identity():
    """Check the polynomial equality against actual tensor relation spaces."""
    (u, t), tensor = bivariate_tensor()
    relations = point.relations_from_gram(sp.Matrix(16, 16, list(tensor)))
    original = normal_families(u, t)[0]
    saturated = saturated_normal_families(u, t)[0]
    for p in range(4):
        difference = {word: sp.expand(u*saturated[p].get(word, 0)
                                      -5*original[p].get(word, 0))
                      for word in set(original[p]) | set(saturated[p])}
        vector = sp.Matrix([[difference.get(word, 0)
                             for word in product(range(4), repeat=2)]])
        if p % 2:
            assert vector.is_zero_matrix
        else:
            color = 2 ^ (p//2)
            frame = sp.Matrix([row for h, row in relations[p] if h == color])
            assert frame.rows == 1
            assert (vector-21*(5*t-2*u)*frame).applyfunc(sp.expand).is_zero_matrix
    return True


def verify_normal_identities(report=lambda _: None):
    """Verify the complete generic normal pencil and its common involution."""
    (u, t), tensor = bivariate_tensor()
    relations = point.relations_from_gram(sp.Matrix(16, 16, list(tensor)))
    assert [len(component) for component in relations] == [6]*4
    normal.verify_shift(relations)
    basis, image = point.paths(relations, 4)
    profile = [[sum(len(basis[p, degree, color]) for color in range(4))
                for degree in range(5)] for p in range(4)]
    assert profile == [[1, 4, 10, 20, 35]]*4
    reduce_form = normal.reducer(basis, image)
    selected = normal_families(u, t)
    assert normal_families(sp.Integer(1), t) == normal.normal_families(t)
    assert verify_saturation_identity()
    blocks = []
    for color in range(4):
        matrix, colors, offsets = normal.normality_matrix(basis, image, color)
        rank = matrix.to_DM().rank()
        nullity = matrix.cols-rank
        assert nullity == [0, 0, 1, 1][color]
        if color >= 2:
            vector = sp.Matrix.vstack(*(reduce_form(p, selected[color-2][p])
                                        for p in range(4)))
            assert not vector.is_zero_matrix
            assert (matrix.to_DM()*vector.to_DM()).is_zero_matrix
        blocks.append({'color': color, 'shape': list(matrix.shape),
                       'rank': rank, 'nullity': nullity})
    for family in selected:
        for p in range(4):
            shifted = {(a ^ (p % 2), b ^ ((p+1) % 2)): value
                       for (a, b), value in family[p].items()}
            assert (reduce_form((p+2) % 4, shifted)
                    == reduce_form((p+2) % 4, family[(p+2) % 4]))
            for a in range(4):
                assert (reduce_form(p, normal.word_product(
                    {(a,): sp.Integer(1)}, family[(p+1) % 4]))
                    == reduce_form(p, normal.word_product(
                        family[p], {(a ^ (p % 2),): sp.Integer(1)})))
    for p in range(4):
        assert (reduce_form(p, normal.word_product(selected[0][p],
                                                  selected[1][(p+2) % 4]))
                == reduce_form(p, normal.word_product(selected[1][p],
                                                      selected[0][(p+2) % 4])))
    report('QQ(u,t): full normal pencil, involution, commutation, A through degree four')
    return {
        'field': 'QQ(u,t)', 'input_denominator': '3*t - 5',
        'normal_families': [[normal.encode_form(component) for component in family]
                            for family in selected],
        'normality_blocks': blocks, 'ambient_profile_through_four': profile,
        'shift': 'letter a at position p maps to a xor (p mod 2), with position shifted by two',
        'normality_involution_commutation_checked': True,
        'scope': 'Identities and dimensions over QQ(u,t); no specialization-safe open '
                 'or all-degree AS assertion is made by this generic verification.'}


if __name__ == '__main__':
    import json
    print(json.dumps(verify_normal_identities(print), indent=2, sort_keys=True))
