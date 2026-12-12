"""Exact proof-boundary checks over Z[q] and Q(t); no numerical sampling.

Run with Python 3 and SymPy.  The checks certify the displayed examples, not
an assertion about the boundary of the AS-regular candidate space.
"""

from itertools import product

import sympy as sp


q, t = sp.symbols("q t")
X, Y = 0, 1
ALPHABET = (X, Y)
BASIS = ((), (X,), (Y,), (X, Y))
# A rule is a scalar times a word; scalar zero denotes the zero polynomial.
RULES = {
    (X, X): (sp.Integer(0), ()),
    (Y, Y): (sp.Integer(0), ()),
    (Y, X): (q, (X, Y)),
}


def word_name(word):
    return "".join("xy"[letter] for letter in word) or "1"


def reduce_word(word, coefficient=sp.Integer(1)):
    """Leftmost reduction, returning (coefficient, irreducible word)."""
    while coefficient != 0:
        place = next(
            (i for i in range(len(word) - 1) if word[i:i + 2] in RULES),
            None,
        )
        if place is None:
            return sp.expand(coefficient), word
        scalar, replacement = RULES[word[place:place + 2]]
        coefficient *= scalar
        word = word[:place] + replacement + word[place + 2:]
    return sp.Integer(0), ()


def reduce_from(word, place):
    """Choose one initial reduction, then finish by leftmost reduction."""
    scalar, replacement = RULES[word[place:place + 2]]
    changed = word[:place] + replacement + word[place + 2:]
    return reduce_word(changed, scalar)


def multiply_normal(left, right):
    a, u = left
    b, v = right
    return reduce_word(u + v, a * b)


def verify_quadratic_example():
    # With degree-lex order and y > x, every nonzero reduction decreases
    # the word.  The only inclusion ambiguities are trivial (all leads have
    # length two), and this enumerates every proper overlap ambiguity.
    overlaps = [
        word for word in product(ALPHABET, repeat=3)
        if word[:2] in RULES and word[1:] in RULES
    ]
    assert overlaps == [(X, X, X), (Y, X, X), (Y, Y, X), (Y, Y, Y)]
    for word in overlaps:
        left = reduce_from(word, 0)
        right = reduce_from(word, 1)
        assert left == right == (sp.Integer(0), ())

    irreducible = []
    for length in range(4):
        for word in product(ALPHABET, repeat=length):
            if not any(word[i:i + 2] in RULES for i in range(length - 1)):
                irreducible.append(word)
    assert tuple(irreducible) == BASIS
    # Every word of length >= 3 contains a length-three subword.  As none
    # of those is irreducible, this is the complete list of normal words.

    multiplication = {
        (u, v): reduce_word(u + v) for u, v in product(BASIS, repeat=2)
    }
    assert multiplication[((X,), (Y,))] == (sp.Integer(1), (X, Y))
    assert multiplication[((Y,), (X,))] == (q, (X, Y))
    for u, v, w in product(BASIS, repeat=3):
        left = multiply_normal(multiplication[u, v], (sp.Integer(1), w))
        right = multiply_normal((sp.Integer(1), u), multiplication[v, w])
        assert left == right

    def top_coefficient(u, v):
        scalar, word = multiplication[u, v]
        return scalar if word == (X, Y) else sp.Integer(0)

    pairing = sp.Matrix([
        [top_coefficient(u, v) for v in ((X,), (Y,))]
        for u in ((X,), (Y,))
    ])
    assert pairing == sp.Matrix([[0, 1], [q, 0]])
    assert sp.expand(pairing.det()) == -q
    assert pairing.subs(q, 0).rank() == 1
    full_pairing = sp.Matrix([
        [top_coefficient(u, v) for v in BASIS] for u in BASIS
    ])
    assert sp.expand(full_pairing.det()) == q
    assert full_pairing.subs(q, 0).rank() == 3
    # All normal forms and identities are polynomial in q.  No inversion
    # of q was used, so the same basis and multiplication include q = 0.
    for scalar, _ in multiplication.values():
        sp.Poly(scalar, q, domain=sp.ZZ)

    print("PASS F_q: critical overlaps "
          + ", ".join(word_name(word) for word in overlaps)
          + " all reduce to zero over Z[q].")
    print("PASS F_q: complete normal basis 1, x, y, xy; "
          "all 64 basis associators vanish.")
    print("PASS F_q: top pairing [[0, 1], [q, 0]], determinant -q; "
          "at q=0 its rank is 1 (full Frobenius pairing rank 3 of 4).")


def verify_conjugation_example():
    y = sp.diag(t, -t)
    g = sp.Matrix([[1, -1 / (2 * t)], [0, 1]])
    x = sp.Matrix([[t, 1], [0, -t]])
    assert g.det() == 1
    difference = (g * y * g.inv() - x).applyfunc(sp.cancel)
    assert difference == sp.zeros(2)
    lam = sp.symbols("lambda")
    characteristic = x.charpoly(lam).as_expr()
    assert sp.expand(characteristic - (lam**2 - t**2)) == 0
    assert sp.discriminant(characteristic, lam) == 4 * t**2
    special_x = x.subs(t, 0)
    special_y = y.subs(t, 0)
    assert special_x == sp.Matrix([[0, 1], [0, 0]])
    assert special_x != sp.zeros(2)
    assert special_x.rank() == 1
    assert special_x**2 == sp.zeros(2)
    assert special_y == sp.zeros(2)
    print("PASS GL_2: g diag(t,-t) g^(-1) = [[t,1],[0,-t]] over Q(t); "
          "det(g)=1 and characteristic discriminant=4*t^2.")
    print("PASS GL_2: special x=[[0,1],[0,0]] is nonzero of rank 1 "
          "with square zero; special y is zero.")


if __name__ == "__main__":
    verify_quadratic_example()
    verify_conjugation_example()
