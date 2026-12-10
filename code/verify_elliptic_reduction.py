#!/usr/bin/env python3
"""Exact non-torsion certificate for the Sklyanin parameter (1,2,3).

2026-12-10 / v0.7.  Python standard library only.

The Hesse cubic X^3+Y^3+Z^3-6XYZ=0 with origin (1:-1:0) is
projectively isomorphic to V^2 W = U^3-864 U W^2-5616 W^3 via
    U=-36X-36Y+12Z, V=252X-252Y, W=X+Y+2Z.
The parameter point (1:2:3) maps to (-8,-28) on the affine model.

At the good prime 5 this point has order 9, while the good reduction
at 17 has only 21 rational points.  If the original point were torsion,
its order would be divisible by 9, giving a rational point of order 9.
Prime-to-17 torsion injects into the reduction at 17, a contradiction.

The finite arithmetic below is a certificate for this argument.  The
reduction homomorphism and prime-to-p torsion injection are mathematical
inputs, not conclusions drawn from a finite orbit computation.
"""

from fractions import Fraction
import json


A, B = -864, -5616
POINT = (-8, -28)
TRANSFORM = ((-36, -36, 12), (252, -252, 0), (1, 1, 2))
INVERSE_SCALE = ((-6, 1, 36), (-6, -1, 36), (6, 0, 216))


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def polynomial_add(*terms):
    result = {}
    for polynomial in terms:
        for exponent, coefficient in polynomial.items():
            result[exponent] = result.get(exponent, 0) + coefficient
            if not result[exponent]:
                del result[exponent]
    return result


def polynomial_scale(polynomial, scalar):
    return {exponent: scalar * value for exponent, value in polynomial.items()
            if scalar * value}


def polynomial_multiply(left, right):
    result = {}
    for a, x in left.items():
        for b, y in right.items():
            exponent = tuple(i + j for i, j in zip(a, b))
            result[exponent] = result.get(exponent, 0) + x * y
    return {e: c for e, c in result.items() if c}


def polynomial_power(polynomial, n):
    result = {(0, 0, 0): 1}
    for _ in range(n):
        result = polynomial_multiply(result, polynomial)
    return result


def linear_form(row):
    return {tuple(int(i == j) for i in range(3)): value
            for j, value in enumerate(row) if value}


def matrix_multiply(left, right):
    return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(3))
                       for j in range(3)) for i in range(3))


def determinant(matrix):
    a, b, c = matrix
    return (a[0] * (b[1] * c[2] - b[2] * c[1])
            - a[1] * (b[0] * c[2] - b[2] * c[0])
            + a[2] * (b[0] * c[1] - b[1] * c[0]))


def verify_projective_model():
    u, v, w = (linear_form(row) for row in TRANSFORM)
    transformed = polynomial_add(
        polynomial_multiply(polynomial_power(v, 2), w),
        polynomial_scale(polynomial_power(u, 3), -1),
        polynomial_scale(polynomial_multiply(u, polynomial_power(w, 2)), -A),
        polynomial_scale(polynomial_power(w, 3), -B),
    )
    hesse = {(3, 0, 0): 1, (0, 3, 0): 1, (0, 0, 3): 1,
             (1, 1, 1): -6}
    require(transformed == polynomial_scale(hesse, 84672),
            "Projective cubic identity failed")
    scalar_identity = tuple(tuple(504 * int(i == j) for j in range(3))
                            for i in range(3))
    require(matrix_multiply(TRANSFORM, INVERSE_SCALE) == scalar_identity,
            "Projective inverse identity failed")
    require(matrix_multiply(INVERSE_SCALE, TRANSFORM) == scalar_identity,
            "Reverse projective inverse identity failed")
    require(determinant(TRANSFORM) == 42336, "Wrong transformation determinant")
    hesse_point = (1, 2, 3)
    image = tuple(sum(row[j] * hesse_point[j] for j in range(3))
                  for row in TRANSFORM)
    require(image == (-72, -252, 9), "Parameter point image failed")
    require(tuple(Fraction(c, image[2]) for c in image[:2]) == POINT,
            "Wrong affine parameter point")
    origin_image = tuple(row[0] - row[1] for row in TRANSFORM)
    require(origin_image == (0, 504, 0), "Origins do not agree")


def is_on_curve(point, prime):
    if point is None:
        return True
    x, y = point
    return (y * y - x * x * x - A * x - B) % prime == 0


def add_points(left, right, prime):
    if left is None:
        return right
    if right is None:
        return left
    x, y = left
    u, v = right
    if x == u and (y + v) % prime == 0:
        return None
    if left == right:
        slope = (3 * x * x + A) * pow(2 * y, -1, prime) % prime
    else:
        slope = (v - y) * pow(u - x, -1, prime) % prime
    result_x = (slope * slope - x - u) % prime
    result = (result_x, (slope * (x - result_x) - y) % prime)
    require(is_on_curve(result, prime), "Addition left the elliptic curve")
    return result


def finite_field_report(prime):
    discriminant = -16 * (4 * A**3 + 27 * B**2)
    require(discriminant % prime != 0, "Reduction is not good")
    counts = [sum(is_on_curve((x, y), prime) for y in range(prime))
              for x in range(prime)]
    cardinality = 1 + sum(counts)
    reduced_point = tuple(c % prime for c in POINT)
    require(is_on_curve(reduced_point, prime), "Parameter is not on the reduction")
    orbit = []
    current = None
    for n in range(1, cardinality + 1):
        current = add_points(current, reduced_point, prime)
        orbit.append(current)
        if current is None:
            break
    require(current is None, "Point order exceeds the group order")
    return {
        "prime": prime,
        "good_reduction": True,
        "number_of_points_over_each_x": counts,
        "group_cardinality": cardinality,
        "parameter_point": reduced_point,
        "parameter_point_order": len(orbit),
        "multiples": orbit,
    }


def main():
    verify_projective_model()
    require(POINT[1]**2 == POINT[0]**3 + A * POINT[0] + B,
            "Rational point is not on the Weierstrass model")
    discriminant = -16 * (4 * A**3 + 27 * B**2)
    require(discriminant == 2**12 * 3**9 * 7**3, "Wrong discriminant")
    reports = [finite_field_report(p) for p in (5, 17)]
    five, seventeen = reports
    require(five["group_cardinality"] == 9, "Wrong count at 5")
    require(five["parameter_point_order"] == 9, "Wrong parameter order at 5")
    require(five["multiples"][2] == (3, 3), "Wrong triple at 5")
    require(seventeen["group_cardinality"] == 21, "Wrong count at 17")
    require(seventeen["parameter_point_order"] == 21, "Wrong parameter order at 17")
    require(seventeen["group_cardinality"] % 9 != 0,
            "The torsion obstruction is absent")
    print(json.dumps({
        "status": "PASS",
        "certificate": "sklyanin-123-nontorsion-v1",
        "hesse_parameter": [1, 2, 3],
        "weierstrass_A_B": [A, B],
        "projective_cubic_identity_scalar": 84672,
        "projective_transform_determinant": 42336,
        "rational_point": POINT,
        "discriminant": discriminant,
        "discriminant_factorization": {"2": 12, "3": 9, "7": 3},
        "reductions": reports,
        "proof_input": "Prime-to-p torsion injects at a prime of good reduction.",
        "conclusion": "The point (1:2:3) on the Hesse cubic has infinite order.",
        "scope": "Exact finite arithmetic supporting the proof; no inference from a bounded orbit over Q.",
    }, indent=2))


if __name__ == "__main__":
    main()
