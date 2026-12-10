#!/usr/bin/env python3
"""Fresh exact inputs for the complete AS locus of the Klein parameter plane.

All five components are regenerated: the smooth open, all seven nodal
boundary opens, all nine residual intersections, four isolated growth and
degree-seven Koszul obstructions, and the entire negative vertical line.
No cached certificate is read.  The finite outputs are assembled with the
proved geometric section-algebra and normal-extension theorems of the
paper; this program is not a formal proof checker.

The AS locus is D(H*Phi) union D(H*Psi), where
 H=(3*t-5)*(25*u-28), Phi=(u-2*t)*(25*u-21*t),
 Psi=(25*u-71*t+28)*(71*u-42*t-70).
The full component payloads are optional; their canonical hashes and the
essential classification data are always returned.

as-decidability, 2026-12-11 / v0.23.
"""

import argparse
from itertools import combinations, product
import json
from pathlib import Path
from time import perf_counter

import sympy as sp

import klein_bivariate_inputs as inputs
import verify_klein_bivariate_locus as smooth
import verify_klein_boundary_locus as nodal
import verify_klein_boundary_points as points
import verify_klein_isolated_obstructions as isolated
from verify_klein_bivariate_boundary import negative_line_certificate


digest = smooth.canonical_digest


def linear_intersection(first, second, variables):
    """The exact rational intersection of two nonparallel affine lines."""
    u, t = variables
    matrix = sp.Matrix([[sp.diff(f, u), sp.diff(f, t)] for f in (first, second)])
    assert all(not entry.free_symbols for entry in matrix)
    if matrix.det() == 0:
        return None
    constants = sp.Matrix([-f.subs({u: 0, t: 0}) for f in (first, second)])
    value = matrix.inv()*constants
    assert all(v.is_Rational for v in value)
    assert first.subs(dict(zip(variables, value))) == 0
    assert second.subs(dict(zip(variables, value))) == 0
    return tuple(value)


def arrangement_certificate():
    u, t = sp.symbols('u t')
    variables = (u, t)
    forms = (3*t-5, 3*t-4, 25*t-14, 2*t-u, 5*t-2*u,
             3*u-10, 5*u-7, 25*u-28, 21*t-25*u)
    H = forms[0]*forms[7]
    first = (u-2*t, 25*u-21*t)
    second = (25*u-71*t+28, 71*u-42*t-70)
    Phi, Psi = sp.prod(first), sp.prod(second)
    all_points = {p for a, b in combinations(forms, 2)
                  if (p := linear_intersection(a, b, variables)) is not None}
    retained = {p for p in all_points if H.subs(dict(zip(variables, p))) != 0}
    listed = {(sp.Rational(a), sp.Rational(b)) for a, b, _ in points.POINTS}
    assert len(retained) == 9 and retained == listed
    expected_bad = {(sp.Rational(a), sp.Rational(b)) for a, b, *_ in isolated.POINTS}
    expected_good = {(sp.Rational(a), sp.Rational(b)) for a, b, kind in points.POINTS
                     if not kind.endswith('graph failure')}
    assert len(expected_bad) == 4 and len(expected_good) == 5
    assert expected_bad.isdisjoint(expected_good)
    assert expected_bad | expected_good == retained

    bad_from_factors, intersections = set(), []
    jacobian = sp.Matrix([[sp.diff(f, x) for x in variables] for f in (Phi, Psi)]).det()
    for a, b in product(first, second):
        p = linear_intersection(a, b, variables)
        assert p is not None
        substitution = dict(zip(variables, p))
        assert H.subs(substitution) != 0
        assert jacobian.subs(substitution) != 0
        bad_from_factors.add(p)
        intersections.append({'first_factor': str(a), 'second_factor': str(b),
                              'point': list(map(str, p)),
                              'jacobian_determinant': str(jacobian.subs(substitution))})
    assert bad_from_factors == expected_bad
    groebner = sp.groebner((Phi, Psi), u, t, domain=sp.QQ, order='lex')
    assert len(groebner.polys) == 2
    with_u = [g.as_expr() for g in groebner.polys if g.as_expr().has(u)]
    without_u = [g.as_expr() for g in groebner.polys if not g.as_expr().has(u)]
    assert len(with_u) == len(without_u) == 1
    assert sp.diff(with_u[0], u) == 1
    expected_quartic = sp.Poly(sp.prod(t-p[1] for p in expected_bad), t, domain=sp.QQ)
    quartic = sp.Poly(without_u[0], t, domain=sp.QQ)
    assert quartic == expected_quartic
    assert quartic.degree() == 4 and sp.gcd(quartic, quartic.diff()).degree() == 0
    assert all(g.subs({u: a, t: b}) == 0 for g in groebner for a, b in expected_bad)

    incidence = []
    for p in sorted(retained):
        incidence.append({'point': list(map(str, p)),
                          'vanishing_boundary_factors': [str(f) for f in forms
                              if f.subs(dict(zip(variables, p))) == 0],
                          'positive': p in expected_good})
    line_records = []
    for name in nodal.LINES:
        s, _, _, (uu, tt) = nodal.line_input(name)
        restricted = [sp.expand(f.subs({u: uu, t: tt}, simultaneous=True)) for f in forms]
        zeros = [i for i, f in enumerate(restricted) if f == 0]
        assert len(zeros) == 1 and zeros[0] not in (0, 7)
        delta = sp.Poly(sp.prod(f for f in restricted if f != 0), s, domain=sp.QQ).sqf_part().monic()
        line_records.append({'line': name, 'defining_factor_index': zeros[0],
                             'delta': str(sp.factor(delta.as_expr()))})
    assert {r['defining_factor_index'] for r in line_records} == set(range(9))-{0, 7}
    return {'variables': ['u', 't'], 'boundary_factors': list(map(str, forms)),
            'H': str(H), 'Phi': str(Phi), 'Psi': str(Psi),
            'principal_AS_chart_equations': [str(H*Phi), str(H*Psi)],
            'nine_residual_points': incidence, 'nodal_line_opens': line_records,
            'four_isolated_points_from_factor_pairs': intersections,
            'isolated_ideal_lex_groebner_basis': list(map(str, groebner)),
            'isolated_ideal_scheme_length': 4,
            'isolated_ideal_is_reduced': True,
            'scope': 'The arrangement complement, seven punctured lines, and '
                     'nine residual points cover D(H). The two-quadric common '
                     'zero scheme is exactly the four displayed reduced points.'}


def compute_certificate(report=lambda _: None, *, include_components=False):
    arrangement = arrangement_certificate()
    report('exact arrangement: nine residual points, five positive and four negative')
    parameters, tensor = inputs.bivariate_tensor()
    input_record = {'parameters': list(map(str, parameters)),
                    'U': [['u', '2'], ['3', '5']],
                    'V': [['2', '3'], ['5', '7']],
                    'S_and_S_prime': [['t', '1'], ['5', '3']],
                    'raw_tensor_sha256': digest(list(map(str, tensor))),
                    'normal_families': 'klein_bivariate_inputs.saturated_normal_families'}
    components = {}
    components['smooth_open'] = smooth.compute_certificate(lambda s: report('smooth: '+s))
    components['nodal_lines'] = {
        'mode': 'all seven nodal boundary lines off their intersections',
        'lines': [nodal.certificate_on_line(name, lambda s, name=name: report(name+': '+s))
                  for name in nodal.LINES]}
    assert [(r['line'], r['delta']) for r in components['nodal_lines']['lines']] == [
        (r['line'], r['delta']) for r in arrangement['nodal_line_opens']]
    components['residual_points'] = points.compute_certificate(lambda s: report('points: '+s))
    components['isolated_obstructions'] = {
        'points': [isolated.compute_point(p, lambda s: report('isolated: '+s), maximum=7)
                   for p in isolated.POINTS],
        'scope': 'All four fibres have exponential growth by the explicitly '
                 'verified free-quotient/free-corner hypotheses. Their finite '
                 'Koszul complexes are exact through degree six and first fail '
                 'in degree seven when that degree is requested. These facts '
                 'do not classify any unexamined parameter.'}
    components['negative_line'] = negative_line_certificate()
    report('whole negative line reconstructed and its free-corner obstruction checked')
    actual_good = {(r['u'], r['t']) for r in components['residual_points']['points']
                   if r['complete_graph_certificate']}
    actual_bad = {tuple(r['parameter_point']) for r in components['isolated_obstructions']['points']}
    declared_good = {tuple(r['point']) for r in arrangement['nine_residual_points'] if r['positive']}
    declared_bad = {tuple(r['point']) for r in arrangement['nine_residual_points'] if not r['positive']}
    assert actual_good == declared_good and actual_bad == declared_bad
    assert components['negative_line']['generic_ambient_dimensions_through_three'] == [[1,4,10,22]]*4
    compact = {
        'version': 'v0.23', 'input': input_record, 'arrangement': arrangement,
        'component_sha256': {name: digest(value) for name, value in components.items()},
        'classification': {
            'input_domain': '3*t-5 != 0',
            'AS_criterion': 'H != 0 and (Phi != 0 or Psi != 0)',
            'AS_locus': 'D(H*Phi) union D(H*Psi)',
            'negative_locus': 'u=28/25 together with the four isolated points',
            'negative_growth': 'exponential, by a free-corner quotient',
            'Frobenius_candidate_locus': 'D(H)',
            'optimal_uniform_internal_degree_cutoff_on_candidate_locus': 7,
            'positive_residual_points': sorted(map(list, actual_good)),
            'isolated_negative_points': sorted(map(list, actual_bad)),
        },
        'mathematical_dependencies': [
            'smooth and nodal section-algebra Koszulity',
            'four-line-cycle, double-conic and concurrent-four-line section-algebra Koszulity',
            'scheme graph recognition from full minor spans',
            'two-normal recognition with automatic low injections',
            'free cyclic-quiver quotient and rank-two free-corner lemma',
            'Koszul-dual finite-bar recognition and its internal-degree indexing'],
        'scope': 'Every component is freshly computed. The displayed complete '
                 'AS classification and optimal cutoff follow from these exact '
                 'inputs and the separately proved mathematical dependencies. '
                 'No cached certificate or prior AS fiber is used. This is not '
                 'a formal proof-assistant verification or a general-dimensional '
                 'classification algorithm.'}
    if include_components:
        compact['components'] = components
    return compact


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--certificate-json', type=Path)
    parser.add_argument('--include-components', action='store_true')
    args = parser.parse_args()
    started = perf_counter()
    def report(message):
        print(f'{perf_counter()-started:.3f}s: {message}', flush=True)
    certificate = compute_certificate(report, include_components=args.include_components)
    if args.certificate_json:
        args.certificate_json.parent.mkdir(parents=True, exist_ok=True)
        args.certificate_json.write_text(json.dumps(certificate, indent=2, sort_keys=True)+'\n')
    print(json.dumps({'status': 'PASS', 'elapsed_seconds': round(perf_counter()-started, 3),
                      'certificate_sha256': digest(certificate),
                      'component_sha256': certificate['component_sha256'],
                      'AS_locus': certificate['classification']['AS_locus']}, indent=2))


if __name__ == '__main__':
    main()
