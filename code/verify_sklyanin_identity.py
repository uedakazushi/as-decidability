#!/usr/bin/env python3
"""Verify the Hesse determinant and annihilator map over Z[a,b,c,u,v,s].

Only Python's standard library is used.  No finite sample can certify that
an elliptic translation has infinite order; that part of the paper is a proof.
"""
from itertools import permutations
import json


def add(*polynomials):
    out = {}
    for p in polynomials:
        for monomial, coefficient in p.items():
            out[monomial] = out.get(monomial, 0) + coefficient
    return {m: c for m, c in out.items() if c}


def scale(p, n):
    return {m: n*c for m, c in p.items() if n*c}


def mul(*polynomials):
    out = {(0,)*6: 1}
    for p in polynomials:
        new = {}
        for m, c in out.items():
            for n, b in p.items():
                k = tuple(x+y for x, y in zip(m, n))
                new[k] = new.get(k, 0) + c*b
        out = {m: c for m, c in new.items() if c}
    return out


def variable(i):
    return {tuple(int(j == i) for j in range(6)): 1}


def main():
    a, b, c, u, v, s = [variable(i) for i in range(6)]
    matrix = [[mul(c,u),mul(b,s),mul(a,v)],
              [mul(a,s),mul(c,v),mul(b,u)],
              [mul(b,v),mul(a,u),mul(c,s)]]
    determinant = {}
    for p in permutations(range(3)):
        inversions = sum(p[i] > p[j] for i in range(3) for j in range(i+1,3))
        determinant = add(determinant, scale(mul(*(matrix[i][p[i]]
                                                   for i in range(3))),
                                             (-1)**inversions))
    expected = add(mul(add(mul(a,a,a),mul(b,b,b),mul(c,c,c)),u,v,s),
                   scale(mul(a,b,c,add(mul(u,u,u),mul(v,v,v),mul(s,s,s))),-1))
    assert determinant == expected
    kernel = [add(mul(a,c,v,v),scale(mul(b,b,u,s),-1)),
              add(mul(b,c,u,u),scale(mul(a,a,v,s),-1)),
              add(mul(a,b,s,s),scale(mul(c,c,u,v),-1))]
    image = [add(*(mul(row[j],kernel[j]) for j in range(3))) for row in matrix]
    assert image == [{}, {}, scale(determinant,-1)]
    print(json.dumps({'status':'PASS','arithmetic':'integer polynomial, exact',
                      'ring':'Z[a,b,c,u,v,s]',
                      'determinant_identity':True,
                      'kernel_identity':'M q = (0,0,-det M)^T'},indent=2))


if __name__ == '__main__':
    main()
