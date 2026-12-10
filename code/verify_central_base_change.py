#!/usr/bin/env python3
"""Exact checks for the certified quartic-center Smith model.

as-decidability, 2026-12-10 / v0.18.

The maintained Klein computation supplies a matrix with 135 unit entries,
two entries h, and three zero source columns.  This verifier does NOT
reconstruct that 896-by-140 matrix.  It independently builds multiplication
in finite jet algebras over QQ and computes the kernel and its residue
image.  High-dimensional annihilator kernels must not be mistaken for
extra nonzero center values.  Polynomial gcd computations also certify
the full annihilators in the listed principal-ideal examples.
"""

import argparse
import hashlib
from itertools import product
import json
from pathlib import Path

import sympy as sp


def jet_multiplication(variables, polynomial, order, forbidden=()):
    """Multiply in QQ[variables]/(m^(order+1), forbidden monomials)."""
    exponents = sorted(
        (a for a in product(range(order + 1), repeat=len(variables))
         if sum(a) <= order
         and not any(all(x >= y for x, y in zip(a, b))
                     for b in forbidden)),
        key=lambda a: (sum(a), a))
    lookup = {a: i for i, a in enumerate(exponents)}
    terms = sp.Poly(polynomial, *variables, domain=sp.QQ).terms()
    matrix = sp.zeros(len(exponents))
    for j, source in enumerate(exponents):
        for power, coefficient in terms:
            target = tuple(x + y for x, y in zip(source, power))
            if target in lookup:
                matrix[lookup[target], j] += coefficient
    return exponents, matrix


def inspect_jet(name, variables, polynomial, order, expected_value_dimension,
                forbidden=()):
    exponents, multiplication = jet_multiplication(
        variables, polynomial, order, forbidden)
    vectors = multiplication.nullspace()
    kernel = (sp.Matrix.hstack(*vectors) if vectors
              else sp.zeros(len(exponents), 0))
    assert (multiplication * kernel).is_zero_matrix
    assert multiplication.rank() + kernel.cols == len(exponents)
    constant = exponents.index((0,) * len(variables))
    residue_rank = kernel[constant, :].rank()
    center_value_dimension = 3 + 2 * residue_rank
    assert center_value_dimension == expected_value_dimension
    return {
        'case': name, 'jet_order': order,
        'jet_algebra_dimension': len(exponents),
        'multiplication_rank': multiplication.rank(),
        'annihilator_vector_dimension': kernel.cols,
        'annihilator_residue_rank': residue_rank,
        'center_vector_dimension': 3 * len(exponents) + 2 * kernel.cols,
        'center_value_dimension': center_value_dimension,
    }


def principal_annihilator(name, variables, defining, element, expected):
    """For R=QQ[x]/(g), certify (g:f)/(g) using gcd in the polynomial UFD."""
    ring = lambda p: sp.Poly(p, *variables, domain=sp.QQ)
    g, f = ring(defining), ring(element)
    common = sp.gcd(g, f)
    if not g:
        assert f
        generator = ring(0)
    else:
        generator = g.exquo(common)
        if generator:
            generator = generator.monic()
        assert not (f * generator).rem(g)
        if f:
            # This coprimality gives the converse divisibility, not just inclusion.
            assert sp.gcd(generator, f.exquo(common)).total_degree() == 0
    assert generator == ring(expected)
    return {'case': name, 'defining_equation': str(defining),
            'element': str(element), 'annihilator_generator': str(generator.as_expr())}


def certificate():
    u, s, t = sp.symbols('u s t')
    jets = []
    for ramification in range(1, 9):
        for order in sorted({0, ramification - 1, ramification, ramification + 2}):
            jets.append(inspect_jet(
                f'ramification_{ramification}', (u,), u ** ramification,
                order, 5 if order < ramification else 3))
    for name, polynomial, first in (
            ('smooth_divisor', s + t ** 2, 1),
            ('crossing_divisor', s * t, 2),
            ('cusp_divisor', s ** 2 + t ** 3, 2),
            ('higher_contact', s ** 5 + t ** 6, 5)):
        for order in (first - 1, first, first + 2):
            jets.append(inspect_jet(
                name, (s, t), polynomial, order, 5 if order < first else 3))
    jets.append(inspect_jet('dual_numbers', (u,), u, 1, 3))
    for order in (1, 2, 4):
        jets.append(inspect_jet(
            'node_jet', (s, t), t, order, 3, forbidden=((1, 1),)))
    for order in (0, 1, 3):
        jets.append(inspect_jet('constant_family', (s, t), 0, order, 5))

    annihilators = [
        principal_annihilator('smooth_domain', (s, t), 0, s * t, 0),
        principal_annihilator('node', (s, t), s * t, t, s),
        principal_annihilator('dual_numbers', (u,), u ** 2, u, u),
        principal_annihilator('nonreduced_order_5', (u,), u ** 5, u ** 2, u ** 3),
        principal_annihilator('constant_on_nonreduced_base', (u,), u ** 2, 0, 1),
    ]
    return {
        'status': 'PASS', 'arithmetic': 'QQ',
        'scope': 'compressed Smith model; original Klein commutator is an external certified input',
        'jet_checks': jets, 'principal_annihilators': annihilators,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--certificate-json', type=Path)
    args = parser.parse_args()
    result = certificate()
    canonical = json.dumps(result, sort_keys=True, separators=(',', ':')).encode()
    digest = hashlib.sha256(canonical).hexdigest()
    if args.certificate_json:
        args.certificate_json.parent.mkdir(parents=True, exist_ok=True)
        args.certificate_json.write_text(
            json.dumps(result, indent=2, sort_keys=True) + '\n', encoding='utf-8')
    print(f"PASS: {len(result['jet_checks'])} exact jet-kernel checks; "
          f"{len(result['principal_annihilators'])} full principal annihilators")
    print(f'canonical SHA256: {digest}')


if __name__ == '__main__':
    main()
