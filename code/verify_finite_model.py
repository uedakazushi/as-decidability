#!/usr/bin/env python3
"""Exact finite checks for cyclic apolar Z-algebras (Python standard library).

The output verifies the listed finite computations; it is not a general
Koszul decision procedure.  A word is a tuple of generator indices.
"""
from fractions import Fraction as Q
from itertools import product, permutations
from math import comb
import json


def words(d, n):
    return list(product(range(d), repeat=n))


def rref(rows):
    """Sparse reduced row echelon basis, with exact rational arithmetic."""
    basis = {}
    for source in rows:
        row = {j: Q(v) for j, v in source.items() if v}
        for p in sorted(basis):
            a = row.get(p, 0)
            if a:
                for j, v in basis[p].items():
                    row[j] = row.get(j, 0) - a * v
                    if not row[j]:
                        del row[j]
        if not row:
            continue
        p = min(row)
        a = row[p]
        row = {j: v / a for j, v in row.items()}
        for q in list(basis):
            a = basis[q].get(p, 0)
            if a:
                old = basis[q].copy()
                for j, v in row.items():
                    old[j] = old.get(j, 0) - a * v
                    if not old[j]:
                        del old[j]
                basis[q] = old
        basis[p] = row
    pivots = sorted(basis)
    return pivots, [basis[p] for p in pivots]


def rank(rows):
    """Sparse echelon rank; columns may be any consistently ordered integers."""
    basis = {}
    for source in rows:
        row = {j: Q(v) for j, v in source.items() if v}
        while row:
            p = min(row)
            if p not in basis:
                a = row[p]
                basis[p] = {j: v / a for j, v in row.items()}
                break
            a = row[p]
            for j, v in basis[p].items():
                row[j] = row.get(j, 0) - a * v
                if not row[j]:
                    del row[j]
    return len(basis)


class Apolar:
    def __init__(self, d, tensor):
        self.d = d
        self.tensor = {tuple(t): Q(c) for t, c in tensor.items() if c}
        assert all(len(t) == d for t in self.tensor)
        self.bases, self.coords, self.kernels, self.rowspaces = {}, {}, {}, {}
        for s in range(d):
            for n in range(d + 1):
                ws = words(d, n)
                ci = {w: j for j, w in enumerate(ws)}
                rows = {w: {} for w in words(d, d - n)}
                for t, c in self.tensor.items():
                    rot = t[s:] + t[:s]
                    row = rows[rot[n:]]
                    j = ci[rot[:n]]
                    row[j] = row.get(j, 0) + c
                pivots, rr = rref(rows.values())
                self.bases[s, n] = [ws[p] for p in pivots]
                self.coords[s, n] = {
                    w: {k: r[j] for k, r in enumerate(rr) if r.get(j, 0)}
                    for j, w in enumerate(ws)
                }
                self.rowspaces[s, n] = [
                    {ws[j]: v for j, v in r.items()} for r in rr
                ]
                kernel = []
                for j in range(len(ws)):
                    if j in pivots:
                        continue
                    rel = {ws[j]: Q(1)}
                    for p, r in zip(pivots, rr):
                        if r.get(j, 0):
                            rel[ws[p]] = -r[j]
                    kernel.append(rel)
                self.kernels[s, n] = kernel

    def dimensions(self):
        return [[len(self.bases[s, n]) for n in range(self.d + 1)]
                for s in range(self.d)]

    def multiply(self, s, left, right):
        n, a = left
        m, b = right
        if n + m > self.d:
            return {}
        x = self.bases[s % self.d, n][a]
        y = self.bases[(s + n) % self.d, m][b]
        return self.coords[s % self.d, n + m][x + y]

    def check_associativity(self):
        for s in range(self.d):
            for a in range(1, self.d + 1):
                for b in range(1, self.d - a + 1):
                    for c in range(1, self.d - a - b + 1):
                        for x in range(len(self.bases[s, a])):
                            for y in range(len(self.bases[(s+a) % self.d, b])):
                                for z in range(len(self.bases[(s+a+b) % self.d, c])):
                                    lhs, rhs = {}, {}
                                    for u, v in self.multiply(s, (a, x), (b, y)).items():
                                        for k, t in self.multiply(s, (a+b, u), (c, z)).items():
                                            lhs[k] = lhs.get(k, 0) + v*t
                                    for u, v in self.multiply(s+a, (b, y), (c, z)).items():
                                        for k, t in self.multiply(s, (a, x), (b+c, u)).items():
                                            rhs[k] = rhs.get(k, 0) + v*t
                                    assert {k:v for k,v in lhs.items() if v} == {
                                        k:v for k,v in rhs.items() if v}

    def coordinate_flag_certificate(self):
        """Check all colon equalities for I_(s,r)=(x_0,...,x_(r-1))E.

        The proposed predecessor is I_(s,r-1) and the proposed colon is
        I_(s+1,r).  Both containment and kernel dimension are checked in
        every internal degree 0,...,d, including the top degree d.
        This is a finite sufficient certificate, not a completeness claim.
        """
        d = self.d
        assert all(len(self.bases[s,1]) == d for s in range(d))

        def piece(s, r, n):
            if n < 1 or n > d:
                return []
            rows = [self.multiply(s, (1,a), (n-1,b))
                    for a in range(r)
                    for b in range(len(self.bases[(s+1) % d,n-1]))]
            return rref(rows)[1]

        def left_product(s, x, n, v):
            out = {}
            for b, c in v.items():
                for k, a in self.multiply(s, (1,x), (n,b)).items():
                    out[k] = out.get(k,0) + c*a
            return {k:a for k,a in out.items() if a}

        failures = []
        for s in range(d):
            for r in range(1,d+1):
                for n in range(d+1):
                    j = piece(s,r-1,n+1)
                    colon = piece(s+1,r,n)
                    source_dim = len(self.bases[(s+1) % d,n])
                    image = [self.multiply(s,(1,r-1),(n,b))
                             for b in range(source_dim)]
                    kernel_dim = source_dim-rank(j+image)+len(j)
                    in_j = all(rank(j+[left_product(s,r-1,n,v)]) == len(j)
                               for v in colon)
                    if len(colon) != kernel_dim or not in_j:
                        failures.append({'start':s,'flag_size':r,'degree':n,
                                         'colon_dimension':kernel_dim,
                                         'proposed_dimension':len(colon),
                                         'containment':in_j})
        return {'valid':not failures,'submodules':d*(d+1),
                'colon_degree_checks':d*d*(d+1),
                'degree_range':[0,d],'failures':failures}

    def quadratic_dimension(self, start, n, dual=False):
        if n < 2:
            return self.d ** n
        table = self.rowspaces if dual else self.kernels
        ws = words(self.d, n)
        wi = {w: j for j, w in enumerate(ws)}

        def rows():
            for p in range(n - 1):
                rels = table[(start + p) % self.d, 2]
                for prefix in words(self.d, p):
                    for suffix in words(self.d, n-p-2):
                        for rel in rels:
                            yield {wi[prefix+w+suffix]: c for w,c in rel.items()}
        return self.d ** n - rank(rows())

    def quadratic_checks(self):
        return [[self.quadratic_dimension(s, n)
                 for n in range(self.d + 2)] for s in range(self.d)]

    def bar_basis(self, s, p, q):
        if not p:
            return [()] if not q else []
        out = []

        def rec(start, count, total, factors):
            if count == 0:
                if total == 0:
                    out.append(tuple(factors))
                return
            for n in range(1, min(self.d, total-count+1)+1):
                for a in range(len(self.bases[start % self.d, n])):
                    rec(start+n, count-1, total-n, factors+[(n,a)])
        rec(s, p, q, [])
        return out

    def bar_differential(self, s, source, target):
        ti = {t: j for j, t in enumerate(target)}
        columns = []
        for t in source:
            col, offset = {}, 0
            for j in range(len(t)-1):
                a, b = t[j], t[j+1]
                for k, c in self.multiply(s+offset, a, b).items():
                    u = t[:j] + ((a[0]+b[0], k),) + t[j+2:]
                    idx = ti[u]
                    col[idx] = col.get(idx, 0) + (-1)**j*c
                offset += a[0]
            columns.append({j:v for j,v in col.items() if v})
        return columns

    def bar_off_diagonal(self, bound):
        failures = []
        for s in range(self.d):
            for q in range(1, bound+1):
                bases = {p:self.bar_basis(s,p,q) for p in range(q+1)}
                diffs, ranks = {}, {0:0, q+1:0}
                for p in range(1,q+1):
                    diffs[p] = self.bar_differential(s,bases[p],bases[p-1])
                    ranks[p] = rank(diffs[p])
                for p in range(2,q+1):
                    for col in diffs[p]:
                        composed = {}
                        for j, a in col.items():
                            for k, b in diffs[p-1][j].items():
                                composed[k] = composed.get(k,0)+a*b
                        assert not any(composed.values()), 'bar differential squared'
                for p in range(1,q):
                    h = len(bases[p])-ranks[p]-ranks[p+1]
                    assert h >= 0
                    if h:
                        failures.append({'start':s,'homological':p,'internal':q,'dimension':h})
        return failures


def determinant_tensor(d):
    ans = {}
    for p in permutations(range(d)):
        inversions = sum(p[i] > p[j] for i in range(d) for j in range(i+1,d))
        ans[p] = (-1)**inversions
    return ans


def main():
    results = []
    for d in (2,3):
        e = Apolar(d, determinant_tensor(d))
        e.check_associativity()
        expected = [comb(d,n) for n in range(d+1)]
        assert e.dimensions() == [expected]*d
        quad = e.quadratic_checks()
        assert quad == [expected+[0]]*d
        hilbert = [[e.quadratic_dimension(s,n,dual=True) for n in range(6)]
                   for s in range(d)]
        assert hilbert == [[comb(d+n-1,n) for n in range(6)]]*d
        off = e.bar_off_diagonal(5)
        assert not off
        certificate = e.coordinate_flag_certificate()
        assert certificate['valid']
        results.append({'example':f'alternating_d{d}','apolar_dimensions':e.dimensions(),
                        'quadratic_quotient_dimensions':quad,'dual_dimensions_through_5':hilbert,
                        'off_diagonal_bar_through_5':off,
                        'finite_filtration_certificate':certificate})
    e = Apolar(3,{(0,0,0):1,(1,1,1):1,(2,2,2):1})
    e.check_associativity()
    assert e.dimensions() == [[1,3,3,1]]*3
    quad = e.quadratic_checks()
    assert quad == [[1,3,3,3,3]]*3
    off = e.bar_off_diagonal(3)
    assert off == [{'start':s,'homological':2,'internal':3,'dimension':2} for s in range(3)]
    certificate = e.coordinate_flag_certificate()
    assert not certificate['valid']
    results.append({'example':'diagonal_d3_nonquadratic','apolar_dimensions':e.dimensions(),
                    'quadratic_quotient_dimensions':quad,'off_diagonal_bar_through_3':off,
                    'coordinate_flag_certificate':certificate})
    e = Apolar(4,determinant_tensor(4))
    e.check_associativity()
    assert e.dimensions() == [[1,4,6,4,1]]*4
    certificate = e.coordinate_flag_certificate()
    assert certificate['valid']
    results.append({'example':'alternating_d4','apolar_dimensions':e.dimensions(),
                    'finite_filtration_certificate':certificate,
                    'scope':'flattenings, associativity and all-degree filtration certificate'})
    print(json.dumps({'arithmetic':'rational, exact','status':'PASS','examples':results},indent=2))


if __name__ == '__main__':
    main()
