#!/usr/bin/env python3
"""First-order certificates for the four non-Koszul Klein fibers.

2026-12-10 / v0.11. Exact arithmetic over F_1009[epsilon]/(epsilon^2).
The first-order parameter is t=a+epsilon. All path spaces through degree
six are computed using unit pivots. In degree seven the residual first
derivative measures ker(M(a)) -> coker(M(a)). Its rank is six at the one
exceptional starting vertex, split into two Klein characters of rank three.

The paper uses the independently verified QQ dimensions and generic AS
regularity to lift this rank certificate, obtaining six elementary divisors
t-a over QQ[t]_(t-a). No floating-point ranks or full Smith forms are used.
"""

import argparse
from functools import cache, reduce
import hashlib
from itertools import product
import json
from math import comb
from operator import xor
from pathlib import Path
from time import perf_counter

import numpy as np
import sympy as sp
import verify_indexed_klein_certificate as point
import verify_klein_family as family

PRIME = 1009
CASES = [('1/2', 2, [1, 3]), ('14/25', 2, [1, 2]),
         ('4/3', 0, [1, 3]), ('25/21', 0, [1, 2])]


@cache
def symbolic_tensor():
    parameter = sp.Symbol('t')
    tensor, _, _ = family.family_input(parameter)
    return parameter, tensor, tensor.diff(parameter)


def first_order_relations(value, prime):
    """Choose relation columns after specialization, keeping their derivatives."""
    parameter, tensor, derivative = symbolic_tensor()
    constant = tensor.subs(parameter, value)
    linear = derivative.subs(parameter, value)
    assert constant.rank() == 6
    flip = [4*j+i for i, j in product(range(4), repeat=2)]
    relations = []
    for base, tangent in [(constant, linear), (constant.T, linear.T)]:
        a = np.array([[point.residue(x, prime) for x in row]
                      for row in base.tolist()], dtype=np.int64)
        b = np.array([[point.residue(x, prime) for x in row]
                      for row in tangent.tolist()], dtype=np.int64)
        free, _ = point.quotient_projection(a.tolist(), 16, prime)
        pivots = [j for j in range(16) if j not in free]
        assert len(pivots) == 6
        part = []
        for j in pivots:
            colors = {int(i)//4 ^ int(i) % 4 for i in np.flatnonzero(a[:, j])}
            assert len(colors) == 1
            h = colors.pop()
            assert all((int(i)//4 ^ int(i) % 4) == h for i in np.flatnonzero(b[:, j]))
            part.append((h, a[:, j].copy(), b[:, j].copy()))
        relations.extend([part, [(h, a[flip], b[flip]) for h, a, b in part]])
    return relations


def quotient_first_order(rows0, rows1, columns, prime):
    """Unit-pivot elimination over dual numbers and its residual linear block.

    Each row is a relation. In the resulting block matrix the unit block
    is identity; the bottom-right block is epsilon times residual. Its
    rank equals the rank of the first normal map for the transposed
    presentation. The projections are used only when residual is zero.
    """
    a = (np.array(rows0, dtype=np.int64).reshape((-1, columns)) % prime
         if rows0 else np.zeros((0, columns), dtype=np.int64))
    b = (np.array(rows1, dtype=np.int64).reshape((-1, columns)) % prime
         if rows1 else np.zeros((0, columns), dtype=np.int64))
    pivots = []
    for column in range(columns):
        r = len(pivots)
        candidates = np.flatnonzero(a[r:, column])
        if not len(candidates):
            continue
        j = r+int(candidates[0])
        a[[r, j]] = a[[j, r]]
        b[[r, j]] = b[[j, r]]
        inverse = pow(int(a[r, column]), -1, prime)
        b[r] = (b[r]*inverse-a[r]*(int(b[r, column])*inverse*inverse % prime)) % prime
        a[r] = a[r]*inverse % prime
        others = [j for j in range(a.shape[0]) if j != r]
        c0 = a[others, column].copy()
        c1 = b[others, column].copy()
        b[others] = (b[others]-c0[:, None]*b[r]-c1[:, None]*a[r]) % prime
        a[others] = (a[others]-c0[:, None]*a[r]) % prime
        pivots.append(column)
    rank = len(pivots)
    free = [j for j in range(columns) if j not in pivots]
    assert not np.any(a[rank:])
    assert not np.any(b[:, pivots])
    q0 = np.zeros((len(free), columns), dtype=np.int64)
    q1 = q0.copy()
    if free:
        q0[np.arange(len(free)), free] = 1
        for j, column in enumerate(pivots):
            q0[:, column] = -a[j, free] % prime
            q1[:, column] = -b[j, free] % prime
    residual = b[rank:, free]
    if rows0:
        source0 = np.asarray(rows0, dtype=np.int64)
        source1 = np.asarray(rows1, dtype=np.int64)
        assert not np.any(q0 @ source0.T % prime)
        if not np.any(residual):
            assert not np.any((q1 @ source0.T+q0 @ source1.T) % prime)
    return free, q0, q1, residual, rank


def rank_witness(matrix, prime):
    """A full-rank square minor, using pivots over the finite field."""
    free_rows, _ = point.quotient_projection(matrix.T.tolist(), matrix.shape[0], prime)
    rows = [i for i in range(matrix.shape[0]) if i not in free_rows]
    free_columns, _ = point.quotient_projection(matrix[rows, :].tolist(), matrix.shape[1], prime)
    columns = [i for i in range(matrix.shape[1]) if i not in free_columns]
    assert len(rows) == len(columns)
    minor = sp.Matrix(matrix[np.ix_(rows, columns)].tolist())
    determinant = int(minor.det()) % prime
    assert determinant
    return {'rank': len(rows), 'rows': rows, 'columns': columns,
            'minor': [[int(x) for x in row] for row in minor.tolist()],
            'determinant_modp': determinant}


def verify_fiber(value, defect_start, defect_colors, prime=PRIME):
    relations = first_order_relations(value, prime)
    bases = {(p, 0, h): [()] if h == 0 else []
             for p, h in product(range(4), repeat=2)}
    prepend = {}

    @cache
    def image(p, word):
        if not word:
            return np.ones(1, dtype=np.int64), np.zeros(1, dtype=np.int64)
        h = reduce(xor, word, 0)
        q0, q1 = prepend[p, len(word), h, word[0]]
        v0, v1 = image((p+1) % 4, word[1:])
        return q0 @ v0 % prime, (q0 @ v1+q1 @ v0) % prime

    all_dimensions, final_blocks = [], []
    for n in range(1, 8):
        dimensions = [0]*4
        for p, h in product(range(4), repeat=2):
            words = [(i,)+word for i in range(4)
                     for word in bases[(p+1) % 4, n-1, h ^ i]]
            offsets = [sum(word[0] < i for word in words) for i in range(5)]
            rows0, rows1 = [], []
            if n >= 2:
                for g, relation0, relation1 in relations[p]:
                    for tail in bases[(p+2) % 4, n-2, g ^ h]:
                        v0 = np.zeros(len(words), dtype=np.int64)
                        v1 = v0.copy()
                        for index in range(16):
                            c0, c1 = int(relation0[index]), int(relation1[index])
                            if not (c0 or c1):
                                continue
                            i, j = divmod(index, 4)
                            s0, s1 = image((p+1) % 4, (j,)+tail)
                            v0[offsets[i]:offsets[i+1]] += c0*s0
                            v1[offsets[i]:offsets[i+1]] += c0*s1+c1*s0
                        rows0.append(v0 % prime)
                        rows1.append(v1 % prime)
            free, q0, q1, residual, rank = quotient_first_order(
                rows0, rows1, len(words), prime)
            bases[p, n, h] = [words[j] for j in free]
            dimensions[p] += len(free)
            if n < 7:
                assert not np.any(residual), (p, n, h)
                for i in range(4):
                    prepend[p, n, h, i] = (q0[:, offsets[i]:offsets[i+1]],
                                           q1[:, offsets[i]:offsets[i+1]])
            else:
                witness = rank_witness(residual, prime) if np.any(residual) else {'rank': 0}
                expected = 3 if p == defect_start and h in defect_colors else 0
                assert witness['rank'] == expected
                assert len(free) == (33 if expected else 30)
                final_blocks.append({'start': p, 'color': h, 'rows': len(rows0),
                                     'columns': len(words), 'special_rank': rank,
                                     'cokernel_dimension': len(free),
                                     'first_normal_map': witness,
                                     'residual_matrix': residual.tolist()})
        expected_dimensions = [comb(n+3, 3)]*4
        if n == 7:
            expected_dimensions[defect_start] += 6
        assert dimensions == expected_dimensions
        all_dimensions.append(dimensions)
    assert sum(x['first_normal_map']['rank'] for x in final_blocks) == 6
    return {'parameter': str(value), 'prime': prime, 'degree_dimensions': all_dimensions,
            'defect_start': defect_start, 'defect_colors': defect_colors,
            'degree_seven_blocks': final_blocks}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--certificate-json', type=Path)
    args = parser.parse_args()
    assert sp.isprime(PRIME)
    started = perf_counter()
    fibers = []
    for parameter, start, colors in CASES:
        result = verify_fiber(sp.Rational(parameter), start, colors)
        fibers.append(result)
        print(f'{perf_counter()-started:.2f}s: t={parameter}, normal rank 3+3 verified', flush=True)
    certificate = {
        'fibers': fibers,
        'scope': 'Exact first jets over F_1009. The lift to QQ and the identification with DVR elementary divisors use the independently proved generic AS regularity and the QQ fiber dimensions from verify_klein_boundary.py. No full symbolic Smith computation is asserted.'}
    canonical = json.dumps(certificate, sort_keys=True, separators=(',', ':'))
    if args.certificate_json:
        args.certificate_json.parent.mkdir(parents=True, exist_ok=True)
        args.certificate_json.write_text(json.dumps(certificate, sort_keys=True, indent=2)+'\n')
    print(json.dumps({'status': 'PASS', 'sympy': sp.__version__, 'numpy': np.__version__,
                      'prime': PRIME, 'parameters': [x[0] for x in CASES],
                      'certificate_sha256': hashlib.sha256(canonical.encode()).hexdigest()}, indent=2))


if __name__ == '__main__':
    main()
