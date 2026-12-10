#!/usr/bin/env python3
"""Complete positive coverage and exact AS-locus output for the Klein curve.

2026-12-10 / v0.14. An exact four-center upper-bound chart is combined
with arithmetic certificates at every remaining irreducible factor.
The AS theorem uses the independently proved generic Hilbert lower bound
and global Frobenius dual. Five negative free-corner certificates and
their first Koszul obstructions are separate established inputs, named
explicitly below. No finite-field failure is interpreted as a negative.

Default: regenerate the generic chart without checkpoints. A staged run
may pass --chart-certificate from verify_klein_as_charts.py; its status
and canonical digest are recorded, and it is not claimed to have been
recomputed in that invocation. All output can be regenerated from the
maintained sources and the compact central-formula input.
"""

import argparse
import hashlib
import json
from pathlib import Path
from time import perf_counter

import sympy as sp

import verify_klein_as_charts as charts
import verify_klein_full_center as center
import verify_klein_locus_cover as arithmetic


def make_chart_certificate(report):
    chart = charts.four_center_chart(report=lambda n, dimensions:
                                     report(f'degree {n}: {dimensions}'))
    return {
        'parameter': 'u', 'coefficient_field': 'QQ(u)',
        'central_formulas_sha256': hashlib.sha256(center.FORMULAS.read_bytes()).hexdigest(),
        'four_center_upper_bound_chart': chart,
        'scope': 'Exact selected-relation reductions and all required '
                 'minor/projection-denominator factors. Centrality and '
                 'the AS conclusion use the separate verified theorems.'}


def complete_cover(chart_certificate, report=lambda message: None):
    assert chart_certificate['central_formulas_sha256'] == hashlib.sha256(
        center.FORMULAS.read_bytes()).hexdigest()
    chart = chart_certificate['four_center_upper_bound_chart']
    assert chart['dimension_status'] == 'upper bounds'
    assert chart['dimensions'] == [charts.PROFILE]*4
    assert chart['dimensions'][0][-1] == 0

    centrality = center.ambient_chart('0123', verify_centers=True)
    assert centrality['central_commutators_checked'] == 80
    report('all eighty generic centrality equations verified')
    # A5 flatness supplies centrality at specializations away from t_*;
    # add every known excluded point explicitly, even if the chart already
    # excludes it. Formula denominators are already tracked by the chart.
    factors = set(chart['exception_factors'])
    factors.update(arithmetic.NEGATIVE_FACTORS)
    factors.update(arithmetic.INPUT_POLES)
    positive = arithmetic.arithmetic_cover(sorted(factors), report)
    assert len(positive['excluded_negative_factors']) == 5
    assert len(positive['excluded_input_poles']) == 2

    x = arithmetic.x
    polynomial = sp.Poly(1, x, domain=sp.ZZ)
    for factor in arithmetic.NEGATIVE_FACTORS:
        polynomial *= arithmetic.primitive_factor(factor)
    assert polynomial.degree() == 5
    assert sp.gcd(polynomial, polynomial.diff()).degree() == 0
    assert polynomial.content() == 1 and polynomial.eval(2) == 96283512
    coefficients = list(map(int, polynomial.all_coeffs()))
    assert coefficients == [98166600, -465547446, 853537599,
                             -751195327, 315370882, -50549800]
    poles = sp.Poly((3*x-5)*(159*x-142), x)
    assert sp.gcd(polynomial, poles).degree() == 0
    return {
        'parameter_domain': 'C minus {5/3,142/159}',
        'four_center_chart_sha256': arithmetic.certificate_digest(chart_certificate),
        'generic_centrality': centrality,
        'arithmetic_positive_coverage': positive,
        'as_locus': {
            'primitive_polynomial_highest_first': coefficients,
            'factored_polynomial': '(2t-1)(25t-14)(3t-4)(21t-25)(31164t-36107)',
            'criterion': 'A(t) is binomial dimension-four AS regular iff delta(t) is nonzero',
            'excluded_parameters': ['1/2', '14/25', '4/3', '25/21', '36107/31164'],
            'optimal_uniform_internal_bar_cutoff_for_dual': 7},
        'proved_dependencies': {
            'global_dual': 'kfl-global-dual: E(t) is quadratic 14641 Frobenius on the whole input domain',
            'generic_hilbert_lower_bound': 'kpf-open-family and ccs-specialization-lower-bound',
            'centrality_specialization': 'kfl-low-flatness and kfl-central-specialization',
            'positive_recognition': 'ccs-boundary-certificate and ccs-arithmetic-boundary',
            'five_negative_fibers': 'kod-free-corner: exponential-growth free-corner quotients',
            'optimal_cutoff': 'kbc-first-koszul-obstruction and kst-first-obstruction; finite-detection U_N is defined for E',
            'family_isomorphism_classification': 'kti-all-parameters-distinct'},
        'scope': 'Positive coverage is recalculated here from the stated chart '
            'and all remaining irreducible factors. The explicit AS polynomial '
            'and optimal cutoff combine it with the named, previously proved '
            'negative and homological results. Only this curve is classified, '
            'not all dimension-four or arbitrary-dimensional candidates.'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--chart-certificate', type=Path)
    parser.add_argument('--certificate-json', type=Path)
    args = parser.parse_args()
    started = perf_counter()

    def report(message):
        print(f'{perf_counter()-started:.3f}s: {message}', flush=True)

    if args.chart_certificate:
        chart_certificate = json.loads(args.chart_certificate.read_text())
        source = 'Loaded separately generated chart; not recomputed in this invocation.'
    else:
        chart_certificate = make_chart_certificate(report)
        source = 'Four-center chart recomputed in this invocation.'
    certificate = complete_cover(chart_certificate, report)
    certificate['chart_prerequisite_status'] = source
    digest = arithmetic.certificate_digest(certificate)
    if args.certificate_json:
        args.certificate_json.parent.mkdir(parents=True, exist_ok=True)
        args.certificate_json.write_text(json.dumps(certificate, sort_keys=True, indent=2)+'\n')
    positive = certificate['arithmetic_positive_coverage']
    print(json.dumps({'status': 'PASS', 'seconds': round(perf_counter()-started, 3),
                      'as_locus': certificate['as_locus'],
                      'positive_factor_count': len(positive['positive_factor_certificates']),
                      'residue_point_count': len(positive['residue_certificates']),
                      'certificate_sha256': digest,
                      'chart_prerequisite_status': source}, indent=2))


if __name__ == '__main__':
    main()
