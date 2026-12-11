#!/usr/bin/env python3
"""Exact coefficient checks for the derivation-rank-one normal forms.

The paper proves exhaustiveness of the group orbits and intrinsic recovery
of the flag.  This script checks the general transformation identities,
normalizing formulas, stabilizer equations, curvature actions, natural
symmetrization, and the four low-rank separating invariants over QQ.
It is not a numerical sample or a formal verification of the full proof.
"""

import sympy as sp
from fractions import Fraction

from classify_fourfold_one_derivation import classify


x, y, z, w = sp.symbols("x y z w")
quadratic_basis = (x**2, x*y, y**2)


def equal(left, right):
    assert sp.cancel(sp.expand(left-right)) == 0, (left, right)


def equal_vector(left, right):
    assert len(left) == len(right)
    for lterm, rterm in zip(left, right):
        equal(lterm, rterm)


def coeffs(polynomial):
    polynomial = sp.Poly(sp.expand(polynomial), x, y)
    return sp.Matrix([polynomial.coeff_monomial(q) for q in quadratic_basis])


def substitute(polynomial, first, second):
    return sp.expand(polynomial.subs({x: first, y: second}, simultaneous=True))


def torus(coefficients, u, v):
    a, b, c, d = coefficients
    return sp.Matrix((a*u, b*v**2/u, c*u**2/v, d*v))


def curvature_quotient(polynomial, relation, eliminated_monomial):
    coefficient = sp.Poly(polynomial, x, y).coeff_monomial(eliminated_monomial)
    return sp.expand(polynomial-coefficient*relation)


def check_image_two():
    a, b, c, d, p, q, r, s = sp.symbols("a b c d p q r s")
    u, v, lam = sp.symbols("u v lam", nonzero=True)
    matrix = sp.Matrix(((a, b), (c, d)))
    # Invertibility of D makes the no-mixed-term equations equivalent
    # to pq=rs=0; together with det(P)!=0, this forces a monomial P.
    mixed = matrix*sp.Matrix((2*p*q, 2*r*s))
    equal_vector(
        matrix.adjugate()*mixed,
        2*(a*d-b*c)*sp.Matrix((p*q, r*s)),
    )
    target = torus((a, b, c, d), u, v)
    px, py = lam*u*x, lam*v*y
    equal(substitute(a*x**2+b*y**2, px, py),
          lam**2*u*(target[0]*x**2+target[1]*y**2))
    equal(substitute(c*x**2+d*y**2, px, py),
          lam**2*v*(target[2]*x**2+target[3]*y**2))

    equal_vector(torus((a, b, c, d), 1/a, 1/d),
                 (1, a*b/d**2, c*d/a**2, 1))
    equal_vector(torus((a, b, c, 0), 1/a, c/a**2),
                 (1, b*c**2/a**3, 1, 0))
    # u^3=(bc^2)^-1 is represented without choosing an algebraic root.
    equal_vector(torus((0, 1/(c**2*u**3), c, 0), u, c*u**2),
                 (0, 1, 1, 0))
    aa, bb, cc, dd = target
    equal(aa*bb/dd**2, a*b/d**2)
    equal(cc*dd/aa**2, c*d/a**2)
    equal(bb*cc**2/aa**3, b*c**2/a**3)
    # The exchange x<->y acts by (a,b,c,d)->(d,c,b,a).
    swapped = (d, c, b, a)
    equal(substitute(a*x**2+b*y**2, y, x),
          swapped[2]*x**2+swapped[3]*y**2)
    equal(substitute(c*x**2+d*y**2, y, x),
          swapped[0]*x**2+swapped[1]*y**2)


def check_image_one():
    s, u, lam = sp.symbols("s u lam", nonzero=True)
    t, aa, bb, cc, alpha, beta = sp.symbols("t A B C alpha beta")
    px, py = s*x+t*y, u*y
    f = aa*x**2+bb*x*y+cc*y**2
    equal(substitute(f, s*x-bb*u*y/(2*aa), u*y),
          aa*s**2*x**2+(cc-bb**2/(4*aa))*u**2*y**2)
    equal(substitute(bb*x*y+cc*y**2, s*x-cc*u*y/bb, u*y),
          bb*s*u*x*y)

    forms = (x**2, x**2+y**2, x*y, y**2)
    expected = (
        (s*(s-lam), 2*s*t, t**2),
        (s*(s-lam), 2*s*t, t**2+u**2-s*lam),
        (0, s*(u-lam), t*u),
        (0, 0, u**2-s*lam),
    )
    for form, entries in zip(forms, expected):
        equal_vector(coeffs(substitute(form, px, py)-s*lam*form), entries)

    # Curvature actions after removing the im(D) coordinate.
    curvature = alpha*x*y+beta*y**2
    equal(curvature_quotient(substitute(curvature, s*x, u*y), x**2, x**2),
          alpha*s*u*x*y+beta*u**2*y**2)
    for sign in (-1, 1):
        equal(curvature_quotient(
            substitute(curvature, s*x, sign*s*y), x**2+y**2, x**2),
            s**2*(sign*alpha*x*y+beta*y**2))
    curvature = alpha*x**2+beta*y**2
    equal(curvature_quotient(substitute(curvature, s*x, u*y), x*y, x*y),
          alpha*s**2*x**2+beta*u**2*y**2)
    curvature = alpha*x**2+beta*x*y
    transformed = curvature_quotient(substitute(curvature, px, py), y**2, y**2)
    equal(transformed, alpha*s**2*x**2+s*(2*alpha*t+beta*u)*x*y)
    equal(transformed.subs(t, -beta*u/(2*alpha)), alpha*s**2*x**2)

    # f=xy has a valid no-mixed-term chart in the original family.
    xx, yy = (x+y)/2, (x-y)/2
    equal(xx*yy, (x**2-y**2)/4)


def check_flag_equations():
    p, q, r, s = sp.symbols("p q r s")
    h, lam = sp.symbols("h lam", nonzero=True)
    ellx, elly = sp.symbols("ellx elly")
    ax, bx, cx, ay, by, cy = sp.symbols("ax bx cx ay by cy")
    fa, fb, fc = sp.symbols("fa fb fc")
    dx = ax*x**2+bx*x*y+cx*y**2
    dy = ay*x**2+by*x*y+cy*y**2
    ff = fa*x**2+fb*x*y+fc*y**2

    def bracket(left, right):
        # The first three coordinates lie in H; the last is the w coefficient.
        delta_left = left[0]*dx+left[1]*dy+left[2]*ff
        delta_right = right[0]*dx+right[1]*dy+right[2]*ff
        return sp.expand(right[3]*delta_left-left[3]*delta_right)

    mx, my, mz = sp.symbols("mx my mz")
    image_w = (mx, my, mz, lam)
    equal(bracket((p, q, 0, 0), image_w), lam*(p*dx+q*dy))
    equal(bracket((r, s, 0, 0), image_w), lam*(r*dx+s*dy))
    equal(bracket((ellx, elly, h, 0), image_w),
          lam*(ellx*dx+elly*dy+h*ff))
    # The free H translation in w drops out of all three equations.
    for coordinate in (mx, my, mz):
        equal(sp.diff(bracket((ellx, elly, h, 0), image_w), coordinate), 0)


def check_intrinsic_invariants():
    # PBW order x,y,z,w; Sym^2(V)->A_2 is identity plus lower block entries.
    monomials = (x**2, x*y, x*z, y**2, y*z, z**2, x*w, y*w, z*w, w**2)
    entries = sp.symbols("a0:9")
    deltas = [entries[3*i]*x**2+entries[3*i+1]*x*y+entries[3*i+2]*y**2
              for i in range(3)]
    matrix = sp.eye(10)
    for column, delta in zip((6, 7, 8), deltas):
        polynomial = sp.Poly(-delta/2, x, y, z, w)
        for row, monomial in enumerate(monomials):
            matrix[row, column] += polynomial.coeff_monomial(monomial)
    assert matrix.det() == 1

    forms = (x**2, x**2+y**2, x*y, y**2)
    variables = (x, y, z, w)
    ranks = []
    for form in forms:
        full = sp.hessian(form, variables)/2
        quotient = sp.hessian(form.subs({y: 0, z: 0}), (x, w))/2
        ranks.append((full.rank(), quotient.rank()))
    assert ranks == [(1, 1), (2, 1), (2, 0), (1, 0)]
    assert len(set(ranks)) == 4

    # [v,u]=u^2 for (u,v)=(x,-w) is the Jordan relation.
    # With D(x)=y^2 instead, y,z are central and [x,w]=y^2:
    # this is precisely the rank-zero square-curvature presentation.
    for form in (x**2, y**2):
        def bracket(left, right):
            return (right[3]*left[0]-left[3]*right[0])*form
        equal(bracket((0, 0, 0, -1), (1, 0, 0, 0)), form)
        for central in ((0, 1, 0, 0), (0, 0, 1, 0)):
            for basis in sp.eye(4).tolist():
                equal(bracket(central, basis), 0)


def check_classifier():
    """Fixed representatives and independently substituted coordinate changes."""
    def key(kind, **parameters):
        return {"family": "one_derivation", "type": kind, **parameters}

    examples = [
        ((1, 2, 3, 1, 0, 1, 0), key("I", sum="5", product="6", epsilon=1)),
        ((1, 0, 0, 1, 1, 0, 1), key("I", sum="0", product="0", epsilon=0)),
        ((1, 2, 1, 0, 0, 1, 0), key("II", tau="2", epsilon=1)),
        ((0, 1, 1, 0, 0, 0, 0), key("III", epsilon=0)),
        ((1, 0, 0, 0, 0, 0, 0), key("IV", curvature="zero")),
        ((1, 0, 0, 0, 0, 1, 0), key("IV", curvature="xy")),
        ((1, 0, 0, 0, 0, 0, 1), key("IV", curvature="y^2")),
        ((1, 0, 0, 0, 0, 1, 1), key("IV", curvature="xy+y^2")),
        ((1, 1, 0, 0, 0, 2, 1), key("V", curvature="finite", beta_squared="4")),
        ((1, -2, 0, 0, 0, 1, 1), key("V", curvature="finite", beta_squared="-2")),
        ((1, 1, 0, 0, 1, 0, 1), key("V", curvature="zero")),
        ((1, 1, 0, 0, 0, 1, 0), key("V", curvature="infinity")),
        ((1, 1, 0, 0, 0, 0, 1), key("V", curvature="finite", beta_squared="0")),
        ((1, -1, 1, -1, 1, 2, 1), key("VI", curvature="x^2")),
        ((1, -1, 1, -1, 1, -2, 1), key("VI", curvature="y^2")),
        ((1, -1, 1, -1, 5, -6, 5), key("VI", curvature="x^2+y^2")),
        ((1, -1, 1, -1, 1, 0, -1), key("VI", curvature="zero")),
        ((0, 1, 0, 0, 1, 0, 0), key("VII", curvature="x^2")),
        ((0, 1, 0, 0, 0, 1, 0), key("VII", curvature="xy")),
        ((0, 1, 0, 0, 0, 0, 1), key("VII", curvature="zero")),
        ((0, 0, 0, 0, 1, 2, 1), key("VII", curvature="zero")),
        ((0, 0, 0, 0, 0, 1, 0), {"family": "central_curvature", "rank": 2}),
        ((0, 0, 0, 0, 0, 0, 0), {"family": "polynomial"}),
    ]
    for coefficients, expected in examples:
        assert classify(*coefficients) == expected

    def change_coordinates(coefficients, linear, scale_w=1, scale_z=1,
                           shift_x=0, shift_y=0):
        a, b, c, d, r, s, t = map(sp.Rational, coefficients)
        p, q, rr, ss = map(sp.Rational, linear)
        determinant = p*ss-q*rr
        assert determinant != 0
        old_x, old_y = (ss*x-q*y)/determinant, (-rr*x+p*y)/determinant
        dx, dy, curvature = a*x**2+b*y**2, c*x**2+d*y**2, r*x**2+s*x*y+t*y**2
        # These follow directly from [p*x+q*y,scale_w*w], and
        # [scale_z*z+shift_x*x+shift_y*y,scale_w*w].
        new_dx = scale_w*substitute(p*dx+q*dy, old_x, old_y)
        new_dy = scale_w*substitute(rr*dx+ss*dy, old_x, old_y)
        new_curvature = scale_w*substitute(
            scale_z*curvature+shift_x*dx+shift_y*dy, old_x, old_y)
        cx, cy, cf = coeffs(new_dx), coeffs(new_dy), coeffs(new_curvature)
        assert cx[1] == cy[1] == 0
        return tuple(Fraction(int(v.p), int(v.q))
                     for v in (cx[0], cx[2], cy[0], cy[2], *cf))

    # Rational diagonal changes, a swap, w/z rescaling and z shears
    # preserve the square chart for every fixed example.
    for coefficients, expected in examples:
        changed = change_coordinates(
            coefficients, (2, 0, 0, -3),
            scale_w=5, scale_z=7, shift_x=11, shift_y=-13,
        )
        assert classify(*changed) == expected
        changed = change_coordinates(coefficients, (0, 1, 1, 0))
        assert classify(*changed) == expected

    # A genuinely nondiagonal rational change preserving x^2+y^2,
    # with additional w and z scales, checks the kernel-coordinate step.
    changed = change_coordinates(
        (1, 1, 0, 0, 0, 2, 1), (3, 4, -4, 3),
        scale_w=2, scale_z=-5, shift_x=7, shift_y=3,
    )
    assert classify(*changed) == key("V", curvature="finite", beta_squared="4")
    try:
        classify(1.0, 0, 0, 0, 0, 0, 0)
    except TypeError:
        pass
    else:
        raise AssertionError("the classifier silently accepted floating-point input")


def main():
    check_image_two()
    check_image_one()
    check_flag_equations()
    check_intrinsic_invariants()
    check_classifier()
    print("PASS: rank-two torus normalizations and invariants; rank-one stabilizers")
    print("      and curvature actions; flag equations; symmetrization and rank pairs.")
    print("      Canonical rational keys: all seven types, boundary curvatures,")
    print("      central overlaps, and relation-preserving coordinate changes.")
    print("Scope: exact polynomial identities over QQ; orbit completeness and")
    print("       intrinsic-flag/indexed-rigidity proofs remain in the manuscript.")


if __name__ == "__main__":
    main()
