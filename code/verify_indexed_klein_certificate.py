#!/usr/bin/env python3
"""Finite arithmetic certificate for an indexed minimal-period-four example.

Input and point-configuration routines adapted from uedakazushi/nc-p3,
commit dd42d5bfc1cbfe78d66b4e95f87a55ce2ade7d54:
  verify_klein_two_doublets.py, verify_klein_period_four_center.py,
  verify_klein_generic_isomorphisms.py.
The modular degree-14 computation, quadratic-dual checks, and assembled
certificate are maintained here for as-decidability (2026-12-10 / v0.8).

All arithmetic is exact: QQ, F_1009, and F_12619.  No floating point is used.
The accompanying proof, not a truncated-Hilbert heuristic, supplies global
central freeness, Koszul exactness, characteristic-zero lifting and period.
Dependencies: SymPy 1.14.0 and NumPy (tested version reported in the output).
"""
import argparse
import hashlib
import json
from pathlib import Path
from functools import cache, reduce
from itertools import combinations, combinations_with_replacement, product, permutations
from collections import Counter
from math import gcd, comb
from operator import xor
import numpy as np
import sympy as sp

K = range(4)
INDICES = range(4)
P = 12619

def cross_blocks(u, v):
    x = sp.Matrix(2, 2, lambda a, c: v[c, a]*u[a, c ^ 1])
    y = sp.Matrix(2, 2, lambda c, a: u[a, c]*v[c, a ^ 1])
    assert y.det() == -x.det()
    return x, y

def other_completion(a, x, y):
    b = y*a.inv()*x
    i, j, t = sp.symbols('i j t')
    candidate = sp.Matrix([[i, a[0,1]], [a[1,0], j]])
    error = y*candidate.adjugate()*x - t*b
    coeff, rhs = sp.linear_eq_to_matrix([error[0,1], error[1,0]], [i, j])
    i1,j1 = coeff.inv()*rhs
    pencil = candidate.subs({i:i1, j:j1})
    quotient,remainder = sp.div(sp.Poly(pencil.det()-t,t), sp.Poly(t-a.det(),t))
    assert remainder.is_zero and quotient.degree() == 1
    return pencil.subs(t,-quotient.nth(0)/quotient.nth(1))

def gram(u,v,a,second):
    x,y = cross_blocks(u,v)
    def thick(block):
        return block.row_join(x).col_join(y.row_join(y*block.inv()*x))
    mats = [thick(a),thick(second).T]
    def thin(i,j):
        return u[i,j-2] if i < 2 else v[i-2,j]
    def value(i,j,k,l):
        if i ^ j ^ k ^ l:
            return 0
        h = i ^ j
        return mats[h][i,k] if h < 2 else thin(i,j)*thin(k,l ^ 1)
    w = sp.Matrix(16,16,lambda i,j:value(i//4,i%4,j//4,j%4))
    assert w.rank() == 6
    assert all(value(i,j,k,l) == value(k,j,i,l) for i,j,k,l in product(INDICES,repeat=4))
    return w

def modular_points(w, prime):
    coords = sp.symbols('x:4')
    ev = sp.Matrix.vstack(*[(sp.Matrix(4,4,col).T*sp.Matrix(coords)).T
                            for col in w.columnspace()])
    minors = [sp.Poly(ev[list(rows),:].det(method='domain-ge'),*coords)
              for rows in combinations(range(6),4)]
    integral = []
    for poly in minors:
        denom, numerator = poly.clear_denoms(convert=True)
        assert denom % prime
        integral.append(numerator.as_expr())
    def triangular(equations, variables):
        if not variables:
            return [()] if all(int(f)%prime == 0 for f in equations) else []
        g = sp.groebner(equations,*variables,modulus=prime,order='lex')
        if list(g) == [1]:
            return []
        assert g.is_zero_dimensional
        last = variables[-1]
        eliminant = sp.Poly(g.polys[-1].as_expr(),last,modulus=prime)
        coefficients = [int(c) for c in eliminant.all_coeffs()]
        answers = []
        for root in range(prime):
            value = 0
            for c in coefficients:
                value = (value*root+c)%prime
            if value:
                continue
            factor = sp.Poly(last-root,last,modulus=prime)
            while eliminant.degree() and eliminant.eval(root)==0:
                eliminant = eliminant.exquo(factor)
            rest = [eq.subs(last,root) for eq in g]
            answers.extend(pt+(root,) for pt in triangular(rest,variables[:-1]))
        assert eliminant.degree()==0  # All geometric roots were found over the prime field.
        return answers
    points = []
    for i in INDICES:
        prefix = (0,)*i+(1,)
        eq = [f.subs(dict(zip(coords,prefix))) for f in integral]
        points.extend(prefix+pt for pt in triangular(eq,coords[i+1:]))
    return points

def relations_from_gram(w):
    flip = [4*j+i for i,j in product(K,repeat=2)]
    relations = []
    for matrix in (w,w.T):
        rel = sp.Matrix.hstack(*matrix.columnspace()).T
        homogeneous = [(i^j, row) for row in rel.tolist()
                       for i,j in [divmod(next(k for k,x in enumerate(row) if x),4)]]
        relations += [homogeneous,[(h,[row[j] for j in flip]) for h,row in homogeneous]]
    return relations

def paths(relations,maximum):
    basis = {(p,0,h): [()] if h==0 else [] for p,h in product(K,repeat=2)}
    prepend = {}
    @cache
    def word_image(p,word):
        if not word:
            return sp.ones(1,1)
        h = reduce(xor,word,0)
        return prepend[p,len(word),h,word[0]]*word_image((p+1)%4,word[1:])
    for n in range(1,maximum+1):
        for p,h in product(K,repeat=2):
            cols = [(i,)+w for i in K for w in basis[(p+1)%4,n-1,h^i]]
            offsets = [sum(w[0]<i for w in cols) for i in range(5)]
            rows = []
            if n>=2:
                for g,row in relations[p]:
                    for tail in basis[(p+2)%4,n-2,g^h]:
                        vector = sp.zeros(1,len(cols))
                        for index,value in enumerate(row):
                            if value:
                                i,j = divmod(index,4)
                                vector[:,offsets[i]:offsets[i+1]] += value*word_image((p+1)%4,(j,)+tail).T
                        rows.append(vector)
            mat = sp.Matrix.vstack(*rows) if rows else sp.zeros(0,len(cols))
            reduced,piv = mat.to_DM().rref()
            free = [i for i in range(len(cols)) if i not in piv]
            q = sp.zeros(len(free),len(cols))
            for a,i in enumerate(free):
                q[a,i]=1
            if piv and free:
                rref = reduced.to_Matrix()
                for j,col in enumerate(piv):
                    q[:,col] = -rref[j,free].T
            basis[p,n,h]=[cols[i] for i in free]
            for i in K:
                prepend[p,n,h,i]=q[:,offsets[i]:offsets[i+1]]
    return basis,word_image

def commuting_space(basis,image,h,char,period=1):
    dims = [len(basis[p,4,h]) for p in K]
    starts = [sum(dims[:p]) for p in range(5)]
    rows = []
    for p,i in product(K,repeat=2):
        z = (p+1)%4
        left = sp.Matrix.hstack(*(image(p,w+(i,)) for w in basis[p,4,h]))
        right = sp.Matrix.hstack(*(image(p,(i,)+w) for w in basis[z,4,h]))
        block = sp.zeros(left.rows,starts[-1])
        block[:,starts[p]:starts[p+1]] = left
        block[:,starts[z]:starts[z+1]] = -((-1)**((char&i).bit_count()))*(period if z==0 else 1)*right
        rows.append(block)
    return sp.Matrix.vstack(*rows).to_DM().nullspace().to_Matrix().T

def normalize(v,prime=P):
    k = pow(next(x for x in v if x%prime),-1,prime)
    return tuple(x*k%prime for x in v)

def kernel(rows,prime=P):
    for inds in combinations(range(rows.rows),3):
        m = rows[list(inds),:]
        v = [(-1)**i*int(m[:,[j for j in range(4) if j!=i]].det())%prime for i in range(4)]
        if any(v):
            assert all(int(x)%prime == 0 for x in rows*sp.Matrix(v))
            return normalize(v,prime)
    raise ValueError('Expected a one-dimensional point kernel')

def framed(points,prime=P):
    planes = set()
    for a,b,c in combinations(points,3):
        coeff = []
        for i in range(4):
            j,k,l = [n for n in range(4) if n!=i]
            det = (a[j]*(b[k]*c[l]-b[l]*c[k])-a[k]*(b[j]*c[l]-b[l]*c[j])
                   +a[l]*(b[j]*c[k]-b[k]*c[j]))
            coeff.append((-1)**i*det%prime)
        assert any(coeff)
        inds = tuple(i for i,q in enumerate(points) if sum(x*y for x,y in zip(coeff,q))%prime == 0)
        if len(inds)>3:
            planes.add(inds)
    assert len(planes)==48 and all(len(pl)==4 for pl in planes)
    incidences = [sum(i in pl for pl in planes) for i in range(20)]
    assert Counter(incidences) == {8:4, 10:16}
    basis = sp.Matrix.hstack(*(sp.Matrix(q) for q,n in zip(points,incidences) if n==8))
    inv = basis.inv_mod(prime)
    return [normalize(tuple(map(int,inv*sp.Matrix(q))),prime) for q in points]

def number_of_maps(source,target,prime=P):
    pivot = next(i for i,q in enumerate(source) if all(q))
    count = 0
    for perm in permutations(range(4)):
        ordered = [tuple(q[j] for j in perm) for q in source]
        for target_pivot in target:
            if not all(target_pivot):
                continue
            d = [t*pow(v,-1,prime)%prime for t,v in zip(target_pivot,ordered[pivot])]
            image = {normalize(tuple(z*y for z,y in zip(q,d)),prime) for q in ordered}
            count += image==set(target)
    return count

def residue(value, prime):
    value = sp.Rational(value)
    assert int(value.q) % prime
    return int(value.p) * pow(int(value.q), -1, prime) % prime


def quotient_projection(rows, columns, prime):
    """Exact modular echelon reduction and projection to free columns."""
    a = np.array(rows, dtype=np.int64).reshape((-1, columns)) if rows else np.zeros((0, columns), dtype=np.int64)
    a %= prime
    pivots = []
    for column in range(columns):
        r = len(pivots)
        candidates = np.flatnonzero(a[r:, column])
        if not len(candidates):
            continue
        pivot = r + int(candidates[0])
        a[[r, pivot]] = a[[pivot, r]]
        a[r, column:] = a[r, column:] * pow(int(a[r, column]), -1, prime) % prime
        if r + 1 < a.shape[0]:
            coefficients = a[r+1:, column].copy()
            a[r+1:, column:] = (a[r+1:, column:] - coefficients[:, None] * a[r, column:][None, :]) % prime
        pivots.append(column)
    free = [i for i in range(columns) if i not in set(pivots)]
    projection = np.zeros((len(free), columns), dtype=np.int64)
    if free:
        projection[np.arange(len(free)), free] = 1
        for r in range(len(pivots)-1, -1, -1):
            j = pivots[r]
            projection[:, j] = -(projection[:, j+1:] @ a[r, j+1:]) % prime
    return free, projection


def modular_paths(rules, maximum, prime, label):
    """Insert every defining relation; retain suffix-compatible path bases."""
    bases = {(p, 0, h): [()] if h == 0 else [] for p, h in product(K, repeat=2)}
    prepend = {}

    @cache
    def evaluate(p, word):
        if not word:
            return np.ones(1, dtype=np.int64)
        h = reduce(xor, word, 0)
        return prepend[p, len(word), h, word[0]] @ evaluate((p+1) % 4, word[1:]) % prime

    dimensions = [[1] for _ in K]
    for n in range(1, maximum+1):
        for p, h in product(K, repeat=2):
            words = [(i,) + w for i in K for w in bases[(p+1) % 4, n-1, h ^ i]]
            offsets = [sum(w[0] < i for w in words) for i in range(5)]
            rows = []
            for g, relation in rules[p]:
                length = len(next(iter(relation)))
                if n < length:
                    continue
                for tail in bases[(p+length) % 4, n-length, g ^ h]:
                    row = np.zeros(len(words), dtype=np.int64)
                    for term, coefficient in relation.items():
                        i = term[0]
                        row[offsets[i]:offsets[i+1]] += coefficient * evaluate((p+1) % 4, term[1:] + tail)
                    rows.append(row % prime)
            free, projection = quotient_projection(rows, len(words), prime)
            bases[p, n, h] = [words[i] for i in free]
            for i in K:
                prepend[p, n, h, i] = projection[:, offsets[i]:offsets[i+1]]
        for p in K:
            dimensions[p].append(sum(len(bases[p, n, h]) for h in K))
        print(f'{label}: degree {n}, dimensions {[d[-1] for d in dimensions]}', flush=True)
    return bases, evaluate, dimensions


def quadratic_dual(relations):
    result = []
    for rels in relations:
        matrix = sp.Matrix([row for _, row in rels])
        vectors = matrix.nullspace()
        assert matrix.rank() == 6 and len(vectors) == 10
        part = []
        for vector in vectors:
            support = [i for i, value in enumerate(vector) if value]
            colors = {i // 4 ^ i % 4 for i in support}
            assert len(colors) == 1
            part.append((colors.pop(), list(vector)))
        result.append(part)
    return result


def relation_rules(relations, prime):
    return [[(h, {divmod(i, 4): residue(value, prime) for i, value in enumerate(row) if value})
             for h, row in rels] for rels in relations]


def frobenius_ranks(basis, image, prime=None):
    ranks = []
    for p in K:
        row_ranks = []
        for r in range(5):
            left = [w for h in K for w in basis[p, r, h]]
            right = [w for h in K for w in basis[(p+r) % 4, 4-r, h]]
            entries = []
            for u in left:
                row = []
                for v in right:
                    value = image(p, u+v)
                    assert len(value) in (0, 1)
                    row.append(value[0] if len(value) else 0)
                entries.append(row)
            if prime is None:
                rank = sp.Matrix(entries).rank()
            else:
                free, _ = quotient_projection(entries, len(right), prime)
                rank = len(right) - len(free)
            row_ranks.append(rank)
        assert row_ranks == [1, 4, 6, 4, 1]
        ranks.append(row_ranks)
    return ranks


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--certificate-json', type=Path)
    args = parser.parse_args()
    prime = 1009
    u, v = sp.Matrix([[1, 2], [3, 5]]), sp.Matrix([[2, 3], [5, 7]])
    s = sp.Matrix([[2, 1], [5, 3]])
    second = other_completion(s, *cross_blocks(u, v))
    assert second == sp.Matrix([[sp.Rational(123,196), 1], [5, sp.Rational(1335,176)]])
    w = gram(u, v, s, second)
    relations = relations_from_gram(w)
    assert all(len(rels) == 6 for rels in relations)

    rational_basis, rational_image = paths(relations, 5)
    assert all([sum(len(rational_basis[p,n,h]) for h in K) for n in range(6)] == [1,4,10,20,35,56] for p in K)
    dual = quadratic_dual(relations)
    dual_basis, dual_image = paths(dual, 5)
    dual_dimensions = [[sum(len(dual_basis[p,n,h]) for h in K) for n in range(6)] for p in K]
    assert dual_dimensions == [[1,4,6,4,1,0]] * 4
    ranks_q = frobenius_ranks(dual_basis, dual_image)

    centers = []
    central_dimensions = []
    for h in K:
        space = commuting_space(rational_basis, rational_image, h, 0)
        central_dimensions.append(space.cols)
        choices = [[1,3,5], [2,7,11]] if h == 0 else [[1,0], [0,1]] if h == 1 else []
        for coefficients in choices:
            vector = space * sp.Matrix(coefficients)
            vector *= sp.ilcm(*(entry.q for entry in vector))
            vector /= reduce(gcd, map(int, vector))
            data = []
            start = 0
            for p in K:
                words = rational_basis[p,4,h]
                data.append({word: int(vector[start+j]) for j, word in enumerate(words) if vector[start+j]})
                start += len(words)
            centers.append((h, data))
    assert central_dimensions == [3,2,0,0]
    for h, data in centers:
        for p, i in product(K, repeat=2):
            value = sp.zeros(len(rational_basis[p,5,h ^ i]), 1)
            for term, coefficient in data[p].items():
                value += coefficient * rational_image(p, term + (i,))
            for term, coefficient in data[(p+1) % 4].items():
                value -= coefficient * rational_image(p, (i,) + term)
            assert value.is_zero_matrix

    rules = relation_rules(relations, prime)
    a_basis, a_image, dimensions_a = modular_paths(rules, 14, prime, 'A/F1009')
    expected_a = [comb(n+3, 3) for n in range(15)]
    assert dimensions_a == [expected_a] * 4
    for h, data in centers:
        for p, i in product(K, repeat=2):
            value = np.zeros(len(a_basis[p,5,h ^ i]), dtype=np.int64)
            for term, coefficient in data[p].items():
                value += (coefficient % prime) * a_image(p, term + (i,))
            for term, coefficient in data[(p+1) % 4].items():
                value -= (coefficient % prime) * a_image(p, (i,) + term)
            assert not np.any(value % prime)

    eb, ei, dimensions_e = modular_paths(relation_rules(dual, prime), 5, prime, 'dual/F1009')
    assert dimensions_e == dual_dimensions
    ranks_p = frobenius_ranks(eb, ei, prime)
    for h, data in centers:
        for p in K:
            rules[p].append((h, {term: coefficient % prime for term, coefficient in data[p].items()}))
    _, _, dimensions_c = modular_paths(rules, 13, prime, 'central quotient/F1009')
    expected_c = [1,4,10,20,31,40,44,40,31,20,10,4,1,0]
    assert dimensions_c == [expected_c] * 4

    points = modular_points(w, P)
    points_transposed = modular_points(w.T, P)
    assert len(points) == len(set(points)) == 20
    assert len(points_transposed) == len(set(points_transposed)) == 20
    def odd_points(matrix, source_points):
        rel = [sp.Matrix(4,4,col).applyfunc(lambda x: residue(x,P)) for col in matrix.columnspace()]
        odd = [kernel(sp.Matrix.vstack(*(sp.Matrix(1,4,q)*r for r in rel))) for q in source_points]
        assert all(kernel(sp.Matrix.vstack(*((r*sp.Matrix(o)).T for r in rel))) == q for q,o in zip(source_points,odd))
        assert len(set(odd)) == 20
        return odd
    configurations = [framed(q) for q in
                      [points, odd_points(w, points), odd_points(w.T, points_transposed)]]
    projective_maps = [[number_of_maps(x,y) for y in configurations] for x in configurations]
    assert projective_maps == [[4,0,0],[0,4,0],[0,0,4]]

    certificate = {
        'input': {'U': [[1,2],[3,5]], 'V': [[2,3],[5,7]], 'S': [[2,1],[5,3]],
                  'S_prime': [['123/196','1'],['5','1335/176']]},
        'centers': [{'color': h, 'positions': [[{'word': list(word), 'coefficient': coefficient}
                         for word, coefficient in sorted(part.items())] for part in data]} for h,data in centers],
        'quadratic_relations': [[{'color': h,'coefficients': [str(x) for x in row]} for h,row in rels] for rels in relations],
        'prime': prime, 'dimensions_A_all_starts': dimensions_a,
        'dimensions_dual_QQ_and_Fp': dual_dimensions,
        'frobenius_ranks_QQ': ranks_q, 'frobenius_ranks_Fp': ranks_p,
        'quartic_center_dimensions': central_dimensions,
        'central_quotient_dimensions_all_starts': dimensions_c,
        'period_prime': P, 'projective_map_counts': projective_maps,
        'scope': 'Exact finite arithmetic; global claims use the central freeness, duality, reduction and projective configuration proofs.'}
    canonical = json.dumps(certificate, sort_keys=True, separators=(',',':'))
    digest = hashlib.sha256(canonical.encode()).hexdigest()
    if args.certificate_json:
        args.certificate_json.parent.mkdir(parents=True, exist_ok=True)
        args.certificate_json.write_text(json.dumps(certificate, indent=2, sort_keys=True)+'\n')
    print(json.dumps({'status':'PASS', 'sympy':sp.__version__, 'numpy':np.__version__,
                      'center_rank_per_start':sum(expected_c), 'A_check_through':14,
                      'dual_dimensions':dual_dimensions[0], 'quotient_dimensions':expected_c,
                      'projective_map_counts':projective_maps, 'certificate_sha256':digest}, indent=2))


if __name__ == '__main__':
    main()
