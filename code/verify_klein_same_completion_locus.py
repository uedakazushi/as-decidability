#!/usr/bin/env python3
"""Finite cover of the full AS locus of the same-completion Klein curve.

Six rational geometry charts cover the smooth-curve open D(Delta).
Five finite-dimensional algebra charts are combined independently.
Their exact polynomial gcd, not sampling, certifies the open cover.
The five remaining nodal fibers have a separate section-algebra
certificate. The paper proves all-degree Koszulity and AS regularity.

No generated certificate, old-curve AS point, finite-field rank, or
all-degree ambient Hilbert series is an input to this verifier.

as-decidability, 2026-12-10 / v0.20.
"""

import argparse
import hashlib
import json
from pathlib import Path
from time import perf_counter

import sympy as sp

import verify_klein_center_obstruction as source
import verify_klein_elliptic_open as geometric
import verify_klein_nodal_boundary as boundary
from klein_normal_open_inputs import FactorRecorder, compute_open_inputs


GEOMETRIC_CHARTS = (
    ('2', 'natural'), ('0', 'natural'), ('123/196', 'natural'),
    ('2', 'reverse'), ('43/136', 'natural'), ('73/154', 'natural'),
)
ALGEBRAIC_CHARTS = (
    ('2', 'natural'), ('2', 'reverse'), ('2', 'shuffle:1'),
    ('43/136', 'natural'), ('73/154', 'natural'),
)


def primitive(expression, parameter):
    polynomial = sp.Poly(expression, parameter, domain=sp.QQ)
    _, polynomial = polynomial.clear_denoms(convert=True)
    _, polynomial = polynomial.primitive()
    return polynomial if polynomial.LC() > 0 else -polynomial


def factors(polynomial):
    return [str(f.as_expr()) for f, _ in sp.factor_list(polynomial)[1]]


def exclusion_polynomial(certificate, parameter):
    return primitive(sp.prod(sp.sympify(f, locals={'t': parameter})
                             for f in certificate['excluded_factors']), parameter)


def geometry_cover(parameter, report):
    records, common = [], None
    for value, order in GEOMETRIC_CHARTS:
        label = f'geometry t={value}, {order}'
        recorder = FactorRecorder(parameter, base_point=sp.Rational(value), ordering=order)
        data = geometric.compute_geometry(recorder,
                                          lambda message: report(label+': '+message))
        certificate = recorder.certificate()
        polynomial = exclusion_polynomial(certificate, parameter)
        common = polynomial if common is None else sp.gcd(common, polynomial)
        records.append({'selection_point': value, 'ordering': order,
                        'geometry': data, 'open': certificate,
                        'cumulative_gcd_factors': factors(common)})
        report(label+f': open degree {polynomial.degree()}, gcd degree {common.degree()}')
    return common, records


def algebraic_cover(parameter, report):
    records, common = [], None
    for value, order in ALGEBRAIC_CHARTS:
        label = f'algebra t={value}, {order}'
        t, certificate = compute_open_inputs(
            lambda message: report(label+': '+message),
            base_point=sp.Rational(value), ordering=order, injection_mode='dimensions')
        assert t == parameter
        polynomial = exclusion_polynomial(certificate, parameter)
        common = polynomial if common is None else sp.gcd(common, polynomial)
        records.append({'selection_point': value, 'ordering': order,
                        'finite_inputs': certificate,
                        'cumulative_gcd_factors': factors(common)})
        report(label+f': open degree {polynomial.degree()}, gcd degree {common.degree()}')
    return common, records


def input_domain(parameter):
    t, tensor = source.same_completion_curve()
    assert t == parameter
    denominator = sp.lcm([sp.denom(sp.cancel(value)) for value in tensor])
    assert primitive(denominator, t) == sp.Poly(3*t-5, t, domain=sp.ZZ)
    cleared = tensor.applyfunc(lambda value: sp.cancel((3*t-5)*value))
    assert all(sp.denom(value) == 1 for value in cleared)
    limiting = sp.Matrix(16, 16, list(cleared)).subs(t, sp.Rational(5, 3))
    assert limiting.to_DM().rank() == 2
    return {'domain': 'Spec QQ[t,1/(3*t-5)]', 'only_input_pole': '5/3',
            'cleared_projective_limit_flattening_rank': 2,
            'scope': 'The pole is outside the defined family; its displayed '
                     'projective limit is not a rank-six candidate.'}


def compute_certificate(component='all', report=lambda _: None):
    t = sp.Symbol('t')
    delta = sp.Poly((2*t-1)*(3*t-5)*(3*t-4)*(5*t-2)
                    *(21*t-25)*(25*t-14), t, domain=sp.ZZ)
    certificate = {'curve': 'same completion S_prime=S', 'field': 'QQ(t)',
                   'input_domain': input_domain(t), 'component': component,
                   'smooth_open_exclusion_factors': factors(delta)}
    if component in ('all', 'geometry'):
        gcd, records = geometry_cover(t, report)
        assert gcd == delta
        certificate.update({'geometry_charts': records,
                            'geometry_cover_gcd_factors': factors(gcd)})
    if component in ('all', 'finite'):
        gcd, records = algebraic_cover(t, report)
        assert gcd == delta
        certificate.update({'algebraic_charts': records,
                            'algebraic_cover_gcd_factors': factors(gcd),
                            'algebraic_gcd_divides_smooth_exclusion': True,
                            'low_injections': 'From normal ideal images and the '
                            'A/B dimension differences, after the independent '
                            'geometric Hilbert series of C is supplied.'})
    if component == 'all':
        assert all(delta.eval(value) == 0 for value in boundary.NODAL_PARAMETERS)
        nodal_product = sp.Poly(sp.prod(t-value for value in boundary.NODAL_PARAMETERS), t)
        assert nodal_product.monic() == delta.exquo(sp.Poly(3*t-5, t)).monic()
        certificate['boundary_fibers'] = [
            boundary.certificate_at(value, report)
            for value in boundary.NODAL_PARAMETERS+(boundary.SMOOTH_PARAMETER,)]
        certificate['conclusion'] = (
            'Every complex fiber with 3*t-5 != 0 has an independent finite AS '
            'certificate. The two-conic and smooth section-algebra theorems '
            'supply the all-degree conclusion; no assertion is made at the pole.')
    return certificate


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--component', choices=('all', 'geometry', 'finite'), default='all')
    parser.add_argument('--certificate-json', type=Path)
    args = parser.parse_args()
    started = perf_counter()
    def report(message):
        print(f'{perf_counter()-started:.3f}s: {message}', flush=True)
    certificate = compute_certificate(args.component, report)
    canonical = json.dumps(certificate, sort_keys=True, separators=(',', ':'))
    digest = hashlib.sha256(canonical.encode()).hexdigest()
    if args.certificate_json:
        args.certificate_json.parent.mkdir(parents=True, exist_ok=True)
        args.certificate_json.write_text(json.dumps(certificate, indent=2, sort_keys=True)+'\n')
    print(json.dumps({'status': 'PASS', 'component': args.component,
                      'elapsed_seconds': round(perf_counter()-started, 3),
                      'certificate_sha256': digest,
                      'geometry_cover_gcd_factors': certificate.get('geometry_cover_gcd_factors'),
                      'algebraic_cover_gcd_factors': certificate.get('algebraic_cover_gcd_factors'),
                      'boundary_fibers': len(certificate.get('boundary_fibers', []))}, indent=2))


if __name__ == '__main__':
    main()
