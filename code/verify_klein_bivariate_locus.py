#!/usr/bin/env python3
"""Fresh recognition inputs for the whole smooth two-parameter locus.

Rebuilds the geometric quotient, normal identities and finite Frobenius
dual independently from the raw tensor, over QQ(u,t).  The paper's
section-algebra and automatic-low-injection theorems give the all-degree
AS conclusion; this script does not pretend to be a formal proof checker.
No earlier AS fiber or cached certificate is used as an input.

as-decidability, 2026-12-11 / v0.22.
"""

import argparse
import hashlib
import json
from pathlib import Path
from time import perf_counter

import sympy as sp

import verify_klein_bivariate_dual as dual
import verify_klein_bivariate_graph_locus as graphs
import verify_klein_bivariate_normal_locus as normals


def canonical_digest(certificate):
    encoded = json.dumps(certificate, sort_keys=True, separators=(',', ':')).encode()
    return hashlib.sha256(encoded).hexdigest()


def compute_certificate(report=lambda _: None):
    geometric = graphs.compute_certificate(lambda s: report('geometry: '+s))
    normal = normals.compute_certificate(lambda s: report('normality: '+s))
    frobenius = dual.compute_certificate(lambda s: report('dual: '+s))
    parameters = sp.symbols('u t')
    delta = graphs.discriminant(parameters)
    assert sp.expand(sp.sympify(geometric['delta'])-delta) == 0
    assert sp.expand(sp.sympify(normal['delta'])-delta) == 0
    assert sp.expand(sp.prod(map(sp.sympify, frobenius['open_factors']))-delta) == 0
    assert normal['dual_dimensions_through_three'] == [[1, 4, 6, 4]]*4
    assert len(frobenius['quartic_intersection_witnesses']) == 16
    assert len(frobenius['quartic_flattening_witnesses']) == 12
    assert len(geometric['projections']) == 8
    assert geometric['normal_type'] == 'saturated'
    return {
        'version': 'v0.22', 'parameters': ['u', 't'],
        'field': 'QQ(u,t)', 'domain': 'D(Delta_bi)', 'delta': str(delta),
        'geometry': geometric, 'normality': normal, 'dual': frobenius,
        'component_sha256': {
            'geometry': canonical_digest(geometric),
            'normality': canonical_digest(normal),
            'dual': canonical_digest(frobenius)},
        'mathematical_dependencies': [
            'esc-quartic-only-graph', 'esc-finite-graph-recognition',
            'esc-koszul-section-algebra', 'esc-cocycle-koszul',
            'enr-automatic-low-injections', 'enr-two-normal-criterion'],
        'scope': 'Fresh exact finite inputs on the entire nine-line complement. '
                 'The cited proved recognition results imply four-dimensional '
                 'binomial Koszul and two-sided AS regularity. The full '
                 'two-parameter AS locus, especially the boundary, is not '
                 'asserted to equal this open. No formal proof checker was run.'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--certificate-json', type=Path)
    args = parser.parse_args()
    started = perf_counter()

    def report(message):
        print(f'{perf_counter()-started:.3f}s: {message}', flush=True)

    certificate = compute_certificate(report)
    if args.certificate_json:
        args.certificate_json.parent.mkdir(parents=True, exist_ok=True)
        args.certificate_json.write_text(json.dumps(certificate, indent=2, sort_keys=True)+'\n')
    print(json.dumps({
        'status': 'PASS', 'elapsed_seconds': round(perf_counter()-started, 3),
        'certificate_sha256': canonical_digest(certificate),
        'component_sha256': certificate['component_sha256'],
        'domain': certificate['domain']}, indent=2))


if __name__ == '__main__':
    main()
