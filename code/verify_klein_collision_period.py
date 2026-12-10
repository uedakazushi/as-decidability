#!/usr/bin/env python3
"""Exact period-two certificate at the collision of the Klein completions.

The tensor and relation identities are checked over QQ.  At the good prime
9941 the complete determinantal point configurations are enumerated and
proved projectively inequivalent by the existing frame verifier.  The
paper lifts this obstruction to characteristic zero.  AS regularity is a
separate certificate and is not asserted by this program.
"""

import argparse
import hashlib
import json
from itertools import product
from pathlib import Path

import sympy as sp

import verify_indexed_klein_certificate as point
import verify_klein_family as family


def transverse_at_collision(w, parameter, collision):
    indices = list(product(range(4), repeat=4))
    addresses = {ix: i for i, ix in enumerate(indices)}
    values = sp.Matrix([entry.subs(parameter, collision) for entry in w])
    derivative = sp.Matrix([sp.diff(entry, parameter).subs(parameter, collision)
                            for entry in w])
    columns = []
    for position in range(4):
        for j, k in product(range(4), repeat=2):
            column = []
            for ix in indices:
                changed = list(ix)
                changed[position] = k
                column.append(values[addresses[tuple(changed)]]
                              if ix[position] == j else 0)
            columns.append(sp.Matrix(column))
    orbit = sp.Matrix.hstack(*columns)
    ranks = [orbit.to_DM().rank(), orbit.row_join(derivative).to_DM().rank()]
    conormal = sp.zeros(1, 256)
    for ix, sign in [((0, 0, 0, 0), 1), ((1, 1, 1, 1), 1),
                     ((0, 1, 0, 1), -1), ((1, 0, 1, 0), -1)]:
        address = addresses[ix]
        conormal[address] = sign/values[address]
    assert (conormal*orbit).is_zero_matrix
    transverse_value = (conormal*derivative)[0]
    assert ranks == [61, 62]
    assert transverse_value == sp.Rational(6347068, 1017825)
    return {'orbit_rank': ranks[0], 'rank_with_derivative': ranks[1],
            'conormal_derivative': str(transverse_value)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--certificate-json', type=Path)
    args = parser.parse_args()
    parameter = sp.Symbol('u')
    collision = sp.Rational(123, 196)
    prime = 9941
    assert sp.isprime(prime)
    w, relations, second = family.family_input(parameter)
    wc = w.subs(parameter, collision)
    assert second.subs(parameter, collision) == sp.Matrix([[collision, 1], [5, 3]])
    assert wc.rank() == 6

    permutation = sp.Matrix(4, 4, lambda i, j: int(i == (j ^ 1)))
    ip = sp.kronecker_product(sp.eye(4), permutation)
    pi = sp.kronecker_product(permutation, sp.eye(4))
    assert ip*wc*ip.T == wc.T
    for start in range(4):
        source = sp.Matrix([row for _, row in relations[start]]).subs(parameter, collision)
        target = sp.Matrix([row for _, row in relations[(start+2) % 4]]).subs(parameter, collision)
        operator = ip if start % 2 == 0 else pi
        assert source.rank() == target.rank() == 6
        assert (source*operator.T).col_join(target).rank() == 6

    # This routine computes all maximal minors on all four projective charts,
    # and checks that every geometric root was enumerated over the prime field.
    source_points = point.modular_points(wc, prime)
    forms = [sp.Matrix(4, 4, col).applyfunc(lambda a: point.residue(a, prime))
             for col in wc.columnspace()]
    relation_columns = sp.Matrix.hstack(*(form.reshape(16, 1) for form in forms))
    assert relation_columns.to_DM().convert_to(sp.GF(prime)).rank() == 6
    target_points = []
    for x in source_points:
        evaluation = sp.Matrix.vstack(*[(form.T*sp.Matrix(x)).T for form in forms])
        y = point.kernel(evaluation, prime)
        reverse = sp.Matrix.vstack(*[(form*sp.Matrix(y)).T for form in forms])
        assert point.kernel(reverse, prime) == x
        target_points.append(y)
    assert len(source_points) == len(set(source_points)) == 20
    assert len(target_points) == len(set(target_points)) == 20

    # framed checks no three collinear points, no five coplanar points,
    # the 48 four-point planes, and the intrinsic four-point frame.
    frames = [point.framed(source_points, prime), point.framed(target_points, prime)]
    map_counts = [[point.number_of_maps(source, target, prime)
                   for target in frames] for source in frames]
    assert map_counts == [[4, 0], [0, 4]]
    tangent = transverse_at_collision(w, parameter, collision)
    certificate = {
        'parameter': str(collision), 'configuration_prime': prime,
        'period_two_gauge': ['I', 'P', 'I', 'P'],
        'P': [[int(x) for x in permutation.row(i)] for i in range(4)],
        'source_points': source_points, 'target_points': target_points,
        'projective_map_counts': map_counts, 'tangent': tangent,
        'scope': 'Exact period-two identities and a finite-field obstruction to period one; the characteristic-zero lifting and AS regularity are separate proofs.'}
    canonical = json.dumps(certificate, sort_keys=True, separators=(',', ':'))
    digest = hashlib.sha256(canonical.encode()).hexdigest()
    if args.certificate_json:
        args.certificate_json.parent.mkdir(parents=True, exist_ok=True)
        args.certificate_json.write_text(json.dumps(certificate, indent=2, sort_keys=True)+'\n')
    print(json.dumps({'status': 'PASS', 'parameter': str(collision),
                      'configuration_prime': prime, 'point_counts': [20, 20],
                      'projective_map_counts': map_counts, 'tangent': tangent,
                      'certificate_sha256': digest}, indent=2))


if __name__ == '__main__':
    main()
