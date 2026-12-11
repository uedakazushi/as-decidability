#!/usr/bin/env python3
"""Recognize ordinary graded lifts of a stationary double conic over QQ.

Input two independent quadratic cuts in the ordered basis
    XY, XZ, XW, h=Y^2, YZ, YW, ZW, s=W^2
of D_d=S_d!, where d is the constant ribbon difference.
Use --difference d (default 0); d=0 gives the commutative double conic
S_0=QQ[x,y,z,w]/(w^2,xz-y^2).
The output concerns A=(D_d/(cuts))!: four-dimensional binomial AS regularity,
interpreting the rational coefficients over C.  It uses only degrees 0--4,
by rnc-all-stationary-lifts-recognition in ribbon-nonzero-cut.tex.
The historical filename is retained for compatibility; no indexed claim is made.

Example:
    python3 code/recognize_commutative_ribbon_lift.py \
        --cut 0,0,0,1,0,0,0,0 --cut 0,0,0,0,0,0,0,1

Use --cut=... when the first coefficient is negative.  Integers, fractions,
and finite decimal strings are parsed exactly by fractions.Fraction; symbolic
expressions are not accepted.  Valid AS and nonAS results both exit with 0.
Invalid input exits with 2 and is never reported as a mathematical nonAS result.

as-decidability, 2026-12-12 / v0.34.
"""

import argparse
from fractions import Fraction
import json
from pathlib import Path

import sympy as sp

from verify_ribbon_dual_presentation import RibbonNormalForms


CUT_BASIS = ("XY", "XZ", "XW", "h", "YZ", "YW", "ZW", "s")
EXPECTED_DIMENSIONS = [1, 4, 6, 4, 1]


def parse_cut(text):
    """Parse coefficients without evaluating Python or symbolic expressions."""
    entries = text.split(",")
    if len(entries) != 8:
        raise ValueError("each --cut must contain exactly eight comma-separated rational coefficients")
    result = []
    for index, entry in enumerate(entries):
        try:
            value = Fraction(entry.strip())
        except (ValueError, ZeroDivisionError) as exc:
            raise ValueError(f"coefficient {index+1} is not a rational number: {entry!r}") from exc
        result.append(sp.Rational(value.numerator, value.denominator))
    return result


def word_label(word):
    if not word:
        return "1"
    if word == (1, 1):
        return "h"
    if word == (3, 3):
        return "s"
    return "".join("XYZW"[letter] for letter in word)


def quotient_coordinates(relations):
    """Relations are columns; free columns of their transpose give a quotient basis."""
    ambient_dimension = relations.rows
    reduced, pivots = relations.T.rref()
    free = [index for index in range(ambient_dimension) if index not in pivots]
    projection = sp.zeros(len(free), ambient_dimension)
    for row, free_index in enumerate(free):
        projection[row, free_index] = 1
        for relation_row, pivot in enumerate(pivots):
            projection[row, pivot] = -reduced[relation_row, free_index]
    if projection*relations != sp.zeros(len(free), relations.cols):
        raise ArithmeticError("internal quotient-coordinate check failed")
    return free, projection, len(pivots)


def recognize(cuts, difference=0):
    """Return the exact degree-four certificate for two rational cut vectors."""
    if len(cuts) != 2 or any(len(cut) != 8 for cut in cuts):
        raise ValueError("exactly two cut vectors of length eight are required")
    cut_matrix = sp.Matrix.hstack(*(sp.Matrix(cut) for cut in cuts))
    if any(not coefficient.is_Rational for coefficient in cut_matrix):
        raise ValueError("cut coefficients must be exact rational numbers")
    if cut_matrix.rank() != 2:
        raise ValueError("the two quadratic cuts must be linearly independent")

    if not isinstance(difference, (int, Fraction, sp.Rational)):
        raise ValueError("the constant difference must be an exact rational number")
    difference = sp.Rational(difference)
    model = RibbonNormalForms((difference,))
    bases = {degree: model.basis(degree) for degree in range(5)}
    if [word_label(word) for word in bases[2]] != list(CUT_BASIS):
        raise ArithmeticError("the imported PBW basis has changed")

    def coordinates(polynomial, degree):
        normal = model.reduce(polynomial)
        return sp.Matrix([normal.get(word, 0) for word in bases[degree]])

    relations = {0: sp.zeros(1, 0), 1: sp.zeros(4, 0), 2: cut_matrix}
    for degree in (3, 4):
        columns = []
        for left_degree in range(degree-1):
            right_degree = degree-2-left_degree
            for left in bases[left_degree]:
                for cut in cuts:
                    for right in bases[right_degree]:
                        polynomial = {left+word+right: coefficient
                                      for word, coefficient in zip(bases[2], cut)
                                      if coefficient != 0}
                        columns.append(coordinates(polynomial, degree))
        relations[degree] = sp.Matrix.hstack(*columns)
    if relations[3].shape != (12, 16) or relations[4].shape != (16, 64):
        raise ArithmeticError("internal relation-matrix shape check failed")

    quotient_bases, projections, ranks = {}, {}, {}
    for degree in range(5):
        free, projection, rank = quotient_coordinates(relations[degree])
        quotient_bases[degree] = [bases[degree][index] for index in free]
        projections[degree] = projection
        ranks[degree] = rank
    dimensions = [len(quotient_bases[degree]) for degree in range(5)]

    pairings = []
    for degree in range(5):
        left, right = quotient_bases[degree], quotient_bases[4-degree]
        report = {"left_degree": degree, "right_degree": 4-degree,
                  "shape": [len(left), len(right)], "rank": None,
                  "determinant": None, "perfect": None}
        if dimensions[4] == 1:
            matrix = sp.Matrix(len(left), len(right), lambda i, j:
                               (projections[4]*coordinates({left[i]+right[j]: 1}, 4))[0])
            rank = matrix.rank()
            report["rank"] = rank
            report["perfect"] = len(left) == len(right) == rank
            if len(left) == len(right):
                report["determinant"] = str(matrix.det())
        else:
            report["not_computed_reason"] = "degree four is not one-dimensional"
        pairings.append(report)

    dimensions_match = dimensions == EXPECTED_DIMENSIONS
    perfect = (all(item["perfect"] for item in pairings)
               if dimensions[4] == 1 else None)
    status = "AS" if dimensions_match and perfect else "nonAS"
    reasons = []
    if not dimensions_match:
        reasons.append("dimensions through degree four differ from (1,4,6,4,1)")
    if perfect is False:
        reasons.append("at least one multiplication pairing to degree four is not perfect")

    return {
        "version": "0.34", "status": status, "coefficient_field": "QQ",
        "scope": "Ordinary graded stationary lifts A=(D_d/(cuts))! of the double-conic section algebra S_d; four-dimensional binomial AS regularity over C only.",
        "constant_difference": str(difference),
        "theorem": "rnc-all-stationary-lifts-recognition",
        "tested_through_degree": 4, "degree_five_not_tested": True,
        "cut_coefficient_basis": list(CUT_BASIS),
        "cuts": [[str(value) for value in cut] for cut in cuts],
        "dimensions": dimensions, "expected_dimensions": EXPECTED_DIMENSIONS,
        "relation_ranks": {str(degree): ranks[degree] for degree in (2, 3, 4)},
        "relation_matrix_shapes": {str(degree): list(relations[degree].shape)
                                   for degree in (2, 3, 4)},
        "quotient_monomial_bases": {str(degree): [word_label(word) for word in quotient_bases[degree]]
                                    for degree in range(5)},
        "top_generator": word_label(quotient_bases[4][0]) if dimensions[4] == 1 else None,
        "top_pairings": pairings,
        "top_determinants": [item["determinant"] for item in pairings],
        "all_top_pairings_perfect": perfect,
        "failure_reasons": reasons,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--cut", action="append", required=True, metavar="C0,...,C7",
                        help="repeat exactly twice; coefficients in XY,XZ,XW,h,YZ,YW,ZW,s order")
    parser.add_argument("--difference", default="0", metavar="D",
                        help="constant rational ribbon difference (default: 0)")
    parser.add_argument("--certificate-json", type=Path,
                        help="also write the same exact JSON result to this path")
    args = parser.parse_args()
    try:
        if len(args.cut) != 2:
            raise ValueError("supply exactly two --cut arguments")
        try:
            rational_difference = Fraction(args.difference.strip())
        except (ValueError, ZeroDivisionError) as exc:
            raise ValueError("--difference must be a rational number") from exc
        difference = sp.Rational(rational_difference.numerator, rational_difference.denominator)
        result = recognize([parse_cut(value) for value in args.cut], difference=difference)
    except ValueError as exc:
        parser.error(str(exc))
    encoded = json.dumps(result, ensure_ascii=False, indent=2)+"\n"
    if args.certificate_json:
        try:
            args.certificate_json.parent.mkdir(parents=True, exist_ok=True)
            args.certificate_json.write_text(encoded, encoding="utf-8")
        except OSError as exc:
            parser.exit(1, f"could not write certificate: {exc}\n")
    print(encoded, end="")


if __name__ == "__main__":
    main()
