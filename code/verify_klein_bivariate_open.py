#!/usr/bin/env python3
"""Recompute the explicit two-parameter AS certificate from the input tensor.

The primary chart uses the saturated quadratic normal family and rational
pivot-selection point (u,t)=(0,2).  It proves a sufficient principal open,
not the whole AS locus.  Every rank identity is exact over QQ(u,t); the
elliptic section-algebra and two-normal recognition theorems provide the
all-degree conclusion. No previously AS fiber is an input.

as-decidability, 2026-12-11 / v0.21.
"""

import argparse
import hashlib
import json
from pathlib import Path
from time import perf_counter

import sympy as sp

from klein_bivariate_inputs import (
    bivariate_tensor, saturated_normal_families, verify_saturation_identity,
)
from klein_multivariate_certificates import MultivariateFactorRecorder
from klein_normal_open_inputs import compute_finite_inputs
from verify_klein_bivariate_geometry import compute_geometry
from verify_klein_bivariate_tangent import compute_certificate as tangent_certificate


OPEN_DATA = Path(__file__).with_name('data')/'klein-bivariate-open.json'


def combined_open(geometry_open, finite_open, parameters):
    recorder = MultivariateFactorRecorder(parameters, (0, 2))
    for name, certificate in [('geometry', geometry_open), ('finite algebra', finite_open)]:
        for value in certificate['excluded_factors']:
            recorder.add_nonzero(sp.sympify(value), name+' principal-open factor')
    result = recorder.certificate()
    result['product_at_one_two'] = str(sp.prod(
        sp.sympify(value).subs(dict(zip(parameters, (1, 2))))
        for value in result['excluded_factors']))
    assert sp.sympify(result['product_at_one_two']) != 0
    return result


def compact_open_data(certificate):
    result = certificate['combined_open']
    return {
        'version': 'v0.21', 'parameters': ['u', 't'],
        'input_domain': '3*t - 5 != 0',
        'normal_family': 'saturated: q0 replaced by its polynomial 5*q0/u representative',
        'selection_point': ['0', '2'], 'pivot_ordering': 'natural',
        'excluded_factors': result['excluded_factors'],
        'factor_count': len(result['excluded_factors']),
        'product_total_degree': result['product_total_degree'],
        'product_degrees_by_parameter': result['product_degrees_by_parameter'],
        'product_at_base_point': result['product_at_base_point'],
        'product_at_one_two': result['product_at_one_two'],
        'geometric_pencil_structure': certificate['geometry']['pencil_structure'],
        'scope': 'The product P of the displayed primitive irreducible factors is an '
                 'explicit sufficient AS condition. P!=0 implies four-dimensional '
                 'binomial Koszul and two-sided AS regular. The complement is '
                 'not asserted to be non-AS, and Delta!=0 alone is not certified.'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--certificate-json', type=Path)
    parser.add_argument('--component', choices=('all', 'geometry', 'finite'), default='all')
    parser.add_argument('--write-open-data', action='store_true',
                        help='regenerate the compact explicit principal-open formula')
    args = parser.parse_args()
    started = perf_counter()

    def report(message):
        print(f'{perf_counter()-started:.3f}s: {message}', flush=True)

    parameters, tensor = bivariate_tensor()
    assert verify_saturation_identity()
    certificate = {'mode': 'two-parameter saturated normal elliptic AS certificate',
                   'field': 'QQ(u,t)', 'base_point': ['0', '2'],
                   'normal_saturation_identity': True}
    if args.component in ('all', 'geometry'):
        recorder = MultivariateFactorRecorder(parameters, (0, 2))
        certificate['geometry'] = compute_geometry(recorder, report, normal_type='saturated')
        certificate['geometry_open'] = recorder.certificate()
    if args.component in ('all', 'finite'):
        recorder = MultivariateFactorRecorder(parameters, (0, 2))
        certificate['finite'] = compute_finite_inputs(
            tensor, saturated_normal_families(*parameters), recorder, report,
            injection_mode='dimensions')
    if args.component == 'all':
        certificate['tangent_independence'] = tangent_certificate()
        certificate['combined_open'] = combined_open(
            certificate['geometry_open'], certificate['finite'], parameters)
        compact = compact_open_data(certificate)
        if args.write_open_data:
            OPEN_DATA.write_text(json.dumps(compact, indent=2, sort_keys=True)+'\n')
        assert json.loads(OPEN_DATA.read_text()) == compact
        certificate['compact_open_formula_verified'] = True
        report('finite recognition inputs, geometry, independent directions and explicit open agree')
    else:
        assert not args.write_open_data, 'the complete calculation is needed to write the open formula'
    canonical = json.dumps(certificate, sort_keys=True, separators=(',', ':'))
    digest = hashlib.sha256(canonical.encode()).hexdigest()
    if args.certificate_json:
        args.certificate_json.parent.mkdir(parents=True, exist_ok=True)
        args.certificate_json.write_text(json.dumps(certificate, indent=2, sort_keys=True)+'\n')
    summary = {'status': 'PASS', 'component': args.component,
               'elapsed_seconds': round(perf_counter()-started, 3),
               'certificate_sha256': digest}
    if args.component == 'all':
        for key in ('product_total_degree', 'product_degrees_by_parameter',
                    'product_at_base_point', 'product_at_one_two'):
            summary[key] = certificate['combined_open'][key]
        summary['factor_count'] = len(certificate['combined_open']['excluded_factors'])
    print(json.dumps(summary, indent=2))


if __name__ == '__main__':
    main()
