#!/usr/bin/env python3
"""Independent whole-open certificates on all seven nodal Klein boundary lines.

The raw four-tensor is restricted before constructing any relation frame.
Each line is parameterized over QQ(s), with s=u on the horizontal lines
and s=t otherwise.  All intersections with the other discriminant lines
are removed.  Actual minor gcds prove constant ranks everywhere on this
specified open.  All seven opens are AS by the independently proved
two-conic section-algebra and two-normal recognition theorems.  Finite
intersection points are handled by the separate point certificate.

as-decidability, 2026-12-11 / v0.23.
"""

import argparse
import hashlib
import json
from pathlib import Path
from time import perf_counter

import sympy as sp

import klein_bivariate_inputs as inputs
from klein_boundary_locus import compute_line_locus


LINES = ('t=4/3', 't=14/25', 'u=2*t', 'u=5*t/2', 'u=21*t/25',
         'u=7/5', 'u=10/3')


def line_input(name):
    """Construct and restrict the original tensor and polynomial normal forms."""
    assert name in LINES
    (u, t), tensor = inputs.bivariate_tensor()
    s = sp.Symbol('s')
    values = {
        't=4/3': (s, sp.Rational(4, 3)),
        't=14/25': (s, sp.Rational(14, 25)),
        'u=2*t': (2*s, s),
        'u=5*t/2': (5*s/2, s),
        'u=21*t/25': (21*s/25, s),
        'u=7/5': (sp.Rational(7, 5), s),
        'u=10/3': (sp.Rational(10, 3), s),
    }
    uu, tt = values[name]
    restricted = tensor.subs({u: uu, t: tt}, simultaneous=True)
    restricted = restricted.applyfunc(sp.cancel)
    families = inputs.saturated_normal_families(uu, tt)
    return s, restricted, families, (uu, tt)


def certificate_on_line(name, report=lambda _: None, *, base_point=2):
    s, tensor, families, (uu, tt) = line_input(name)
    boundary_factors = [3*tt-5, 3*tt-4, 25*tt-14, 2*tt-uu, 5*tt-2*uu,
                        3*uu-10, 5*uu-7, 25*uu-28, 21*tt-25*uu]
    delta = sp.prod([sp.expand(f) for f in boundary_factors if sp.expand(f) != 0])
    delta = sp.Poly(delta, s, domain=sp.QQ).sqf_part().monic().as_expr()
    result = {'line': name, 'parameterization': {'u': str(uu), 't': str(tt)},
              'field': 'QQ(s)', 'base_point': str(base_point),
              'delta': str(sp.factor(delta)),
              'excluded_points': [str(root) for root in sp.solve(delta, s)]}
    result['certificate'] = compute_line_locus(
        s, tensor, families, delta, base_point=base_point, report=report)
    result['scope'] = 'Every complex point of this line with delta nonzero is AS regular.'
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--line', choices=LINES)
    parser.add_argument('--base-point', default='2')
    parser.add_argument('--certificate-json', type=Path)
    args = parser.parse_args()
    started = perf_counter()

    def report(message):
        print(f'{perf_counter()-started:.3f}s: {message}', flush=True)

    records = []
    for name in [args.line] if args.line else LINES:
        report(f'begin {name}')
        records.append(certificate_on_line(
            name, report, base_point=sp.Rational(args.base_point)))
        report(f'finished {name}')
    certificate = {'mode': 'all seven nodal boundary lines off their intersections',
                   'lines': records}
    canonical = json.dumps(certificate, sort_keys=True, separators=(',', ':'))
    digest = hashlib.sha256(canonical.encode()).hexdigest()
    if args.certificate_json:
        args.certificate_json.parent.mkdir(parents=True, exist_ok=True)
        args.certificate_json.write_text(json.dumps(certificate, indent=2, sort_keys=True)+'\n')
    print(json.dumps({'status': 'PASS', 'elapsed_seconds': round(perf_counter()-started, 3),
                      'certificate_sha256': digest,
                      'opens': [{'line': row['line'],
                                 'delta': row['delta'],
                                 'excluded_points': row['excluded_points']}
                                for row in records]}, indent=2))


if __name__ == '__main__':
    main()
