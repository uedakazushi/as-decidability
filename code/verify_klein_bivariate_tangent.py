#!/usr/bin/env python3
"""Exact independence of the two same-completion parameters modulo GL(4)^4.

as-decidability, 2026-12-11 / v0.21.

The two-parameter tensor uses U=[[u,2],[3,5]], V=[[2,3],[5,7]],
S=S'=[[t,1],[5,3]].  At (u,t)=(1,2), the GL(4)^4 orbit has rank 61
and adjoining the u and t derivatives increases the rank to 63.
Two explicit rational linear functionals annihilate the entire orbit
and evaluate on the two derivatives with determinant -15.

The computation proves first-order independence, not global injectivity
of the parameter map, a classification of fibers, or smoothness of a
candidate moduli space.  All arithmetic is over QQ or QQ(u,t).
"""

import argparse
import hashlib
import json
from pathlib import Path
from time import perf_counter

import sympy as sp

from klein_bivariate_inputs import bivariate_tensor
import verify_indexed_klein_certificate as point
import verify_klein_tangent_space as tangent


def independent_tensor(u, t):
    """Reconstruct the defining blocks independently of the surface helper."""
    U = sp.Matrix([[u, 2], [3, 5]])
    V = sp.Matrix([[2, 3], [5, 7]])
    S = sp.Matrix([[t, 1], [5, 3]])
    X, Y = point.cross_blocks(U, V)
    thick = S.row_join(X).col_join(Y.row_join(Y*S.inv()*X))

    def thin(i, j):
        return U[i, j-2] if i < 2 else V[i-2, j]

    def coefficient(i, j, k, ell):
        if i ^ j ^ k ^ ell:
            return sp.S.Zero
        h = i ^ j
        if h == 0:
            return sp.cancel(thick[i, k])
        if h == 1:
            return sp.cancel(thick[k, i])
        return sp.cancel(thin(i, j)*thin(k, ell ^ 1))

    return sp.Matrix([coefficient(*word) for word in tangent.WORDS])


def compute_certificate():
    (u, t), tensor = bivariate_tensor()
    independent = independent_tensor(u, t)
    assert all(sp.cancel(a-b) == 0 for a, b in zip(tensor, independent))
    symbolic_flattening_ranks = [
        tangent.cyclic_flattening(tensor, p).to_DM().rank()
        for p in range(4)]
    assert symbolic_flattening_ranks == [6]*4

    base = {u: sp.Integer(1), t: sp.Integer(2)}
    vector = tensor.subs(base)
    directions = tensor.jacobian([u, t]).subs(base)
    orbit = tangent.orbit_directions(vector)
    orbit_rank = orbit.to_DM().rank()
    joint_rank = orbit.row_join(directions).to_DM().rank()
    assert orbit_rank == 61 and joint_rank == 63

    # Sparse linear forms in the fixed tensor-coordinate order.
    coefficients = [
        {39: 1, 5: -3, 10: sp.Rational(3, 4),
         17: sp.Rational(3, 2), 27: -1, 34: sp.Rational(-3, 2)},
        {54: 1, 0: 5, 10: sp.Rational(-5, 2),
         20: -2, 27: sp.Rational(10, 3), 51: -5}]
    witnesses = sp.zeros(2, 256)
    for row, entries in enumerate(coefficients):
        for address, coefficient in entries.items():
            witnesses[row, address] = coefficient
    assert (witnesses*orbit).is_zero_matrix
    evaluation = witnesses*directions
    assert evaluation == sp.Matrix([[-3, sp.Rational(3, 2)], [0, 5]])
    assert evaluation.det() == -15

    # Verify that these are actual rank-six candidate directions, not
    # merely arbitrary tensor vectors surviving the orbit quotient.
    constraints = sp.Matrix.vstack(*[
        tangent.rank_tangent_block(vector, p)[0] for p in (0, 1)])
    assert (constraints*directions).is_zero_matrix
    assert (constraints*orbit).is_zero_matrix

    def sparse(vector):
        return {str(j): str(value) for j, value in enumerate(vector) if value}

    return {
        'field': 'QQ(u,t); QQ at the base point',
        'base_point': {'u': '1', 't': '2'},
        'coordinate_order': 'address=64*i+16*j+4*k+ell; 0<=i,j,k,ell<4',
        'symbolic_flattening_ranks': symbolic_flattening_ranks,
        'orbit_rank': orbit_rank,
        'orbit_plus_parameter_rank': joint_rank,
        'quotient_parameter_rank': joint_rank-orbit_rank,
        'tensor_at_base': sparse(vector),
        'parameter_derivatives': [sparse(directions[:, j]) for j in range(2)],
        'orbit_annihilators': [sparse(witnesses.row(j)) for j in range(2)],
        'evaluation_matrix': [[str(x) for x in evaluation.row(j)] for j in range(2)],
        'evaluation_determinant': str(evaluation.det()),
        'scope': 'Two first-order parameter directions are independent modulo '
                 'the full GL(4)^4 orbit. This does not establish global '
                 'fiberwise injectivity, classification, or moduli smoothness.'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--certificate-json', type=Path)
    args = parser.parse_args()
    started = perf_counter()
    certificate = compute_certificate()
    canonical = json.dumps(certificate, sort_keys=True, separators=(',', ':'))
    digest = hashlib.sha256(canonical.encode()).hexdigest()
    if args.certificate_json:
        args.certificate_json.parent.mkdir(parents=True, exist_ok=True)
        args.certificate_json.write_text(
            json.dumps(certificate, indent=2, sort_keys=True)+'\n')
    print(json.dumps({
        'status': 'PASS', 'elapsed_seconds': round(perf_counter()-started, 3),
        'orbit_rank': certificate['orbit_rank'],
        'orbit_plus_parameter_rank': certificate['orbit_plus_parameter_rank'],
        'quotient_parameter_rank': certificate['quotient_parameter_rank'],
        'evaluation_matrix': certificate['evaluation_matrix'],
        'evaluation_determinant': certificate['evaluation_determinant'],
        'certificate_sha256': digest}, indent=2))


if __name__ == '__main__':
    main()
