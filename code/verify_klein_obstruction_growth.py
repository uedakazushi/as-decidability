#!/usr/bin/env python3
"""Exact higher Koszul homology at the non-Koszul Klein fiber u=1/2.

The default calculation ends in internal degree eight and detects the
seven-dimensional H_3 used in the paper's obstruction to a central regular
sequence of length two.  --maximum 9 or 10 reproduces the additional exact
finite-degree tables.  No infinite-growth claim is inferred from a table.
"""

import argparse
import hashlib
import json
from pathlib import Path
from time import perf_counter

import sympy as sp

import verify_indexed_klein_certificate as point
import verify_klein_boundary as boundary


EXPECTED_A = [
    [1]*4, [4]*4, [10]*4, [20]*4, [35]*4, [56]*4, [84]*4,
    [120, 120, 126, 120], [167, 182, 182, 167],
    [260, 270, 260, 244], [388]*4,
]
EXPECTED_H2 = {
    7: [0, 0, 6, 0], 8: [2, 0, 17, 2],
    9: [8, 2, 32, 16], 10: [8, 0, 28, 28],
}
EXPECTED_H3 = {
    7: [0, 0, 0, 0], 8: [0, 7, 0, 0],
    9: [0, 20, 0, 0], 10: [4, 46, 10, 8],
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--maximum', type=int, choices=[8, 9, 10], default=8)
    parser.add_argument('--certificate-json', type=Path)
    args = parser.parse_args()
    started = perf_counter()

    def report(message):
        print(f'{perf_counter()-started:.2f}s: {message}', flush=True)

    _, relations = boundary.input_at(sp.Rational(1, 2))
    report(f'constructing complete QQ relation quotients through degree {args.maximum}')
    basis, image = point.paths(relations, args.maximum)
    dimensions = boundary.dimensions(basis, args.maximum)
    assert dimensions == [[EXPECTED_A[n][p] for n in range(args.maximum+1)]
                          for p in range(4)]
    report('ambient homogeneous dimensions verified')

    dual_basis, dual_image = point.paths(point.quadratic_dual(relations), 5)
    dual_dimensions = boundary.dimensions(dual_basis, 5)
    assert dual_dimensions == [[1, 4, 6, 4, 1, 0]]*4
    frobenius = point.frobenius_ranks(dual_basis, dual_image)
    report('finite Frobenius quadratic dual verified')

    # The shared routine constructs the actual right Koszul differentials
    # from dual multiplication, and checks every differential composition.
    records = boundary.koszul_components(basis, image, dual_basis, dual_image,
                                         args.maximum, 4)
    for record in records:
        n = record['internal_degree']
        for component in record['components']:
            p = component['start']
            expected = [0, 0, EXPECTED_H2.get(n, [0]*4)[p],
                        EXPECTED_H3.get(n, [0]*4)[p], 0]
            assert component['homology'] == expected
    report('all Koszul ranks and homology dimensions verified')

    table = [{'internal_degree': record['internal_degree'],
              'H2': [c['homology'][2] for c in record['components']],
              'H3': [c['homology'][3] for c in record['components']],
              'H4': [c['homology'][4] for c in record['components']]}
             for record in records if record['internal_degree'] >= 7]
    certificate = {
        'parameter': '1/2', 'coefficient_field': 'QQ',
        'maximum_internal_degree': args.maximum,
        'A_dimensions': dimensions, 'dual_dimensions': dual_dimensions,
        'Frobenius_ranks': frobenius, 'Koszul_A': records,
        'scope': 'Exact finite-degree Hilbert dimensions and right Koszul homology. The Ext identification and the obstruction to central regular sequences are proved separately in the paper. Infinite-dimensional central quotients and exponential growth are not claimed.'}
    canonical = json.dumps(certificate, sort_keys=True, separators=(',', ':'))
    digest = hashlib.sha256(canonical.encode()).hexdigest()
    if args.certificate_json:
        args.certificate_json.parent.mkdir(parents=True, exist_ok=True)
        args.certificate_json.write_text(json.dumps(certificate, indent=2, sort_keys=True)+'\n')
    print(json.dumps({'status': 'PASS', 'maximum_internal_degree': args.maximum,
                      'homology_table': table,
                      'certificate_sha256': digest}, indent=2))


if __name__ == '__main__':
    main()
