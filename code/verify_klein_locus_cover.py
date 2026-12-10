#!/usr/bin/env python3
"""Arithmetic completion of the Klein curve's growth chart (v0.14).

2026-12-10. Regenerate an exact generic central-quadric chart and certify
every additional irreducible exceptional factor by a positive arithmetic
certificate. Each successful finite-field point certifies all complex
roots of every primitive irreducible factor passing through that point.
The five independently established negative fibers and the two input
poles are excluded explicitly. Failed arithmetic attempts do not give
negative characteristic-zero conclusions.

The default execution regenerates the generic certificate. For a staged
run, --generic-certificate accepts the JSON produced by the separately
run verify_klein_generic_center_structure.py; this prerequisite and its
digest are recorded explicitly, not presented as recomputed in that run.
Generated JSON is reproducible output, not a tracked input or cache.
"""

import argparse
from collections import defaultdict
import hashlib
import json
from pathlib import Path
from time import perf_counter

import numpy as np
import sympy as sp

import verify_klein_boundary as boundary
import verify_klein_full_center as full_center


x = sp.Symbol('x')
NEGATIVE_FACTORS = ['2*x-1', '25*x-14', '3*x-4', '21*x-25',
                    '31164*x-36107']
INPUT_POLES = ['3*x-5', '159*x-142']


def primitive_factor(value):
    """Primitive integral polynomial, positive leading coefficient."""
    expression = sp.sympify(value.replace('^', '**'),
                           locals={'x': x, 'u': x, 't': x})
    _, integral = sp.Poly(expression, x, domain=sp.QQ).clear_denoms()
    _, integral = integral.primitive()
    integral = integral.set_domain(sp.ZZ)
    if integral.LC() < 0:
        integral = -integral
    assert integral.degree() > 0
    assert integral.domain == sp.ZZ and integral.content() == 1
    assert integral.is_irreducible
    return integral


def factor_key(polynomial):
    return tuple(map(int, polynomial.all_coeffs()))


def residue_roots(polynomial, prime):
    """Horner evaluation of the primitive polynomial at every F_p point."""
    values = np.arange(prime, dtype=np.int64)
    result = np.zeros(prime, dtype=np.int64)
    for coefficient in polynomial.all_coeffs():
        result = (result*values+int(coefficient) % prime) % prime
    roots = [int(value) for value in np.flatnonzero(result == 0)]
    # The integer check is independent of the vectorized root search.
    assert all(int(polynomial.eval(value)) % prime == 0 for value in roots)
    return [value for value in roots
            if 196*8275*(3*value-5)*(159*value-142) % prime]


def certificate_digest(value):
    canonical = json.dumps(value, sort_keys=True, separators=(',', ':'))
    return hashlib.sha256(canonical.encode()).hexdigest()


def arithmetic_cover(factors, report=lambda message: None, prime_limit=20):
    negatives = {factor_key(primitive_factor(value)) for value in NEGATIVE_FACTORS}
    poles = {factor_key(primitive_factor(value)) for value in INPUT_POLES}
    normalized = {factor_key(primitive_factor(value)): primitive_factor(value)
                  for value in factors}
    remaining = {key: value for key, value in normalized.items()
                 if key not in negatives | poles}
    records, points, failures = {}, [], []
    bad_polynomials = [primitive_factor(value) for value in NEGATIVE_FACTORS]
    prime = 1009
    for index in range(prime_limit):
        if not remaining:
            break
        if index:
            prime = int(sp.nextprime(prime))
        assert sp.isprime(prime) and prime*prime < 2**62
        rootmap = defaultdict(list)
        for coefficients, polynomial in remaining.items():
            for value in residue_roots(polynomial, prime):
                if all(int(bad.eval(value)) % prime for bad in bad_polynomials):
                    rootmap[value].append(coefficients)
        for value, covered in sorted(rootmap.items(),
                                     key=lambda item: (-len(item[1]), item[0])):
            covered = [key for key in covered if key in remaining]
            if not covered:
                continue
            try:
                # The linear factor is only an interface to the existing
                # residue verifier. The resulting A/E/center/C calculations
                # depend on (p,r), not on a characteristic-zero factor.
                proof = boundary.algebraic_boundary_certificate(
                    [1, -value], prime, value)
            except (AssertionError, ValueError, ZeroDivisionError) as error:
                failures.append({'prime': prime, 'residue_root': value,
                                 'exception': type(error).__name__})
                continue
            proof.pop('irreducible_polynomial_coefficients')
            proof['scope'] = ('Arithmetic residue certificate. Every assigned '
                'primitive irreducible polynomial is separately checked to '
                'vanish at this residue point. No simple-root assumption.')
            point_index = len(points)
            points.append(proof)
            for coefficients in covered:
                polynomial = remaining.pop(coefficients)
                assert int(polynomial.eval(value)) % prime == 0
                records[coefficients] = point_index
            report(f'p={prime}, r={value}: {len(covered)} factors certified; '
                   f'{len(remaining)} remain')
    assert not remaining, ('Unresolved factors; no positive locus conclusion: '
                           +str([str(f.as_expr()) for f in remaining.values()]))
    return {
        'normalized_exception_factor_count': len(normalized),
        'excluded_negative_factors': [list(key) for key in sorted(negatives & normalized.keys())],
        'excluded_input_poles': [list(key) for key in sorted(poles & normalized.keys())],
        'positive_factor_certificates': [
            {'primitive_coefficients_highest_first': list(coefficients),
             'residue_certificate_index': records[coefficients]}
            for coefficients in sorted(records)],
        'residue_certificates': points,
        'failed_residue_attempts': failures,
        'unresolved_factors': [],
        'scope': 'Finite arithmetic coverage only. The generic chart and the '
            'five negative fibers are separate proved inputs. Every remaining '
            'irreducible factor is positively certified at all complex roots.'}


def growth_cover(generic, report=lambda message: None):
    assert generic['generic_central_commutators_checked'] == 80
    assert generic['central_formulas_sha256'] == hashlib.sha256(
        full_center.FORMULAS.read_bytes()).hexdigest()
    quadric = generic['central_quadratic_relation']
    assert quadric['coefficient_polynomial_gcd'] == '1'
    factors = set(generic['ambient_corner_chart_exclusion_factors'])
    # This is the independently proved three-chart full-center cover.
    # Its exceptional factors are restored here so no generation statement
    # about the five displayed formulas is silently extrapolated.
    factors.update(full_center.expected_common_factors())
    result = arithmetic_cover(sorted(factors), report)
    result['generic_central_structure_certificate_sha256'] = certificate_digest(generic)
    result['growth_conclusion'] = ('The paper combines the ambient one-corner '
        'identity, its square-zero propagation, the full-center finite cover, '
        'and these positive exceptional fibers to prove GKdim B(t)=4 on '
        'the complement of the five negative fibers. It does not infer '
        'AS regularity merely from finite growth.')
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--generic-certificate', type=Path)
    parser.add_argument('--certificate-json', type=Path)
    args = parser.parse_args()
    started = perf_counter()

    def report(message):
        print(f'{perf_counter()-started:.3f}s: {message}', flush=True)

    if args.generic_certificate:
        generic = json.loads(args.generic_certificate.read_text())
        source = 'Loaded the separately generated generic certificate; not recomputed in this invocation.'
    else:
        import verify_klein_generic_center_structure as structure
        generic = structure.compute_certificate(report)
        source = 'Generic central structure recomputed in this invocation.'
    certificate = growth_cover(generic, report)
    certificate['generic_prerequisite_status'] = source
    digest = certificate_digest(certificate)
    if args.certificate_json:
        args.certificate_json.parent.mkdir(parents=True, exist_ok=True)
        args.certificate_json.write_text(json.dumps(certificate, sort_keys=True, indent=2)+'\n')
    print(json.dumps({'status': 'PASS', 'seconds': round(perf_counter()-started, 3),
                      'positive_factor_count': len(certificate['positive_factor_certificates']),
                      'residue_point_count': len(certificate['residue_certificates']),
                      'certificate_sha256': digest,
                      'generic_prerequisite_status': source}, indent=2))


if __name__ == '__main__':
    main()
