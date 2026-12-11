#!/usr/bin/env python3
"""Canonical indexed-isomorphism key for rational one-derivation inputs.

Input order: a b c d r s t, all integers or fractions, for

    [x,w] = a*x^2+b*y^2,  [y,w] = c*x^2+d*y^2,
    [z,w] = r*x^2+s*x*y+t*y^2,  [x,y]=[x,z]=[y,z]=0.

Classification is over C, not over Q.  The normal forms are those in
fourfold-rank-one-normal-forms.tex (I--VII).  If a=b=c=d=0, the polynomial
case and rank-two central curvature have separate keys; rank-one central
curvature is identified with VII, curvature zero.

All rational invariants are reduced strings; no floating-point or
square-root computation is used.  Equality of output JSON keys is
equivalent to indexed isomorphism within this input family.

Example:
    python code/classify_fourfold_one_derivation.py 1 1 0 0 0 2 1
    {"beta_squared":"4","curvature":"finite","family":"one_derivation","type":"V"}

The script does not recognize arbitrary AS4 presentations and does not
claim that the returned coordinates are a moduli scheme.
"""

import argparse
from fractions import Fraction
import json
import re
import sys


_RATIONAL = re.compile(r"[+-]?\d+(?:/[+-]?\d+)?\Z")


def _exact(value):
    """Accept exact internal values without silently accepting a float."""
    if isinstance(value, Fraction):
        return value
    if isinstance(value, int):
        return Fraction(value)
    raise TypeError("coefficients must be integers or fractions.Fraction values")


def _key(kind, **parameters):
    return {"family": "one_derivation", "type": kind, **parameters}


def _curve(kind, representative, **parameters):
    return _key(kind, curvature=representative, **parameters)


def classify(a, b, c, d, r, s, t):
    """Return the canonical key for seven exact rational coefficients."""
    a, b, c, d, r, s, t = map(_exact, (a, b, c, d, r, s, t))

    if not any((a, b, c, d)):
        if not any((r, s, t)):
            return {"family": "polynomial"}
        if s*s == 4*r*t:
            return _curve("VII", "zero")
        return {"family": "central_curvature", "rank": 2}

    if a*d != b*c:
        epsilon = int(s != 0)
        if a and d:
            first, second = a*b/(d*d), c*d/(a*a)
            return _key(
                "I", sum=str(first+second), product=str(first*second),
                epsilon=epsilon,
            )
        if a:
            return _key("II", tau=str(b*c*c/(a*a*a)), epsilon=epsilon)
        if d:
            # Exchange x and y, then use the preceding normalization.
            return _key("II", tau=str(c*b*b/(d*d*d)), epsilon=epsilon)
        return _key("III", epsilon=epsilon)

    # rank(D)=1.  In rational coordinates u,v, choose D(v)=0 and
    # D(u)=A*u^2+B*u*v+C*v^2.  Express F in the same coordinates.
    if a or b:
        k = c/a if a else d/b
        # u=x, v=y-k*x; hence x=u, y=v+k*u.
        A, B, C = a+b*k*k, 2*b*k, b
        R, S, T = r+s*k+t*k*k, s+2*t*k, t
    else:
        # u=y, v=x.
        A, B, C = d, Fraction(0), c
        R, S, T = t, s, r

    if A:
        shift = B/(2*A)
        K = C/A-shift*shift
        # u0=u+shift*v and w0=w/A.  The same w scaling acts on F.
        alpha = R/A
        mixed = (S-2*R*shift)/A
        last = (T-S*shift+R*shift*shift)/A
        if not K:
            # D(u0)=u0^2; quotient curvature is mixed*u0*v+last*v^2.
            representative = {
                (False, False): "zero",
                (True, False): "xy",
                (False, True): "y^2",
                (True, True): "xy+y^2",
            }[(mixed != 0, last != 0)]
            return _curve("IV", representative)

        # Formally y0=sqrt(K)*v gives D(u0)=u0^2+y0^2.
        # Modulo that relation, F is
        # (mixed/sqrt(K))*u0*y0+(last/K-alpha)*y0^2.
        residual = last/K-alpha
        if not residual:
            return _curve("V", "infinity" if mixed else "zero")
        beta_squared = mixed*mixed/(K*residual*residual)
        return _curve("V", "finite", beta_squared=str(beta_squared))

    if B:
        shift = C/B
        # u0=u+shift*v, w0=w/B, so D(u0)=u0*v.
        first = R/B
        last = (T-S*shift+R*shift*shift)/B
        representative = {
            (False, False): "zero",
            (True, False): "x^2",
            (False, True): "y^2",
            (True, True): "x^2+y^2",
        }[(first != 0, last != 0)]
        return _curve("VI", representative)

    # C!=0 because D is nonzero.  w0=w/C makes D(u)=v^2.
    first, mixed = R/C, S/C
    if first:
        return _curve("VII", "x^2")
    if mixed:
        return _curve("VII", "xy")
    return _curve("VII", "zero")


def _parse_rational(value):
    if not _RATIONAL.fullmatch(value):
        raise argparse.ArgumentTypeError(
            "use an exact integer or fraction, for example -3 or 2/5"
        )
    numerator, separator, denominator = value.partition("/")
    try:
        return Fraction(int(numerator), int(denominator) if separator else 1)
    except ZeroDivisionError as error:
        raise argparse.ArgumentTypeError("a denominator cannot be zero") from error


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("a", "b", "c", "d", "r", "s", "t"):
        parser.add_argument(name, type=_parse_rational)
    arguments = sys.argv[1:] if argv is None else list(argv)
    # argparse otherwise regards a negative fraction such as -1/2 as an option.
    if arguments and all(_RATIONAL.fullmatch(value) for value in arguments):
        arguments = ["--", *arguments]
    parsed = parser.parse_args(arguments)
    coefficients = [getattr(parsed, name) for name in ("a", "b", "c", "d", "r", "s", "t")]
    print(json.dumps(classify(*coefficients), sort_keys=True, separators=(",", ":")))


if __name__ == "__main__":
    main()
