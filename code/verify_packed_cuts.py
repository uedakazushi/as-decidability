#!/usr/bin/env python3
"""Exact samples for the numerical estimates in pk-paths, pk-moments, pk-jump, ds-three."""
from itertools import combinations_with_replacement, product
from math import comb, factorial


def pack(d, length, size, s, p):
    def c(x):
        return comb(x + d - 1, d - 1)

    r = length
    while 2*r <= s//8:
        r *= 2
    cost = 0
    sizes = []
    while r >= d:
        budget = c(p-r-length)
        m = max(0, (budget-cost-size*c(r))//c(r+length)+1)
        if m:
            assert cost+(m-1)*c(r+length)+size*c(r) <= budget
        cost += m*c(r+length)
        assert budget < cost + size*c(r)
        assert cost <= c(p)
        sizes.append((r, m))
        r //= 2
    for a in range(d):
        loss = sum(m*(c(r+length)-c(r-a)) for r, m in sizes)
        assert 0 <= c(p-a)-sum(m*c(r-a) for r, m in sizes) <= c(p)-cost+loss
    return sizes


def check_sizes():
    tested = 0
    for d, (length, size), exponent, scale in product(
            range(3, 16), [(1, 1), (2, 2), (6, 3)], range(10, 23), [4, 5, 6]):
        s = 2**exponent + 1
        n = scale*s//4
        p, q = n//2, n-n//2
        left, right = (pack(d, length, size, s, w) for w in (p, q))
        for (r, _), (t, _) in product(left, right):
            assert max(p+t, q+r) < s
            diff = comb(r+t+d-1, d-1) - comb(max(r, t)+d-1, d-1)
            assert diff <= min(r, t)*comb(r+t+d-2, d-2)
        tested += 1
    print("PASS dyadic lengths and intersection differences", tested)


def check_moments():
    for n in range(3):
        seen = set()
        for xs in combinations_with_replacement(range(65), n):
            key = sum(xs), sum(x*x for x in xs)
            assert key not in seen
            seen.add(key)
    six = ((0, 1), (1, -2), (3, 2), (4, -1))
    assert all(sum(c*i**k for i, c in six) == 0 for k in range(3))
    for d in range(3, 20):
        for u in range(1, 90):
            f = comb(u+2*d-1, 2*d-1)
            assert f-comb(u+2*d-2, 2*d-1) == comb(u+2*d-2, 2*d-2)
            assert f*factorial(2*d-1) == factorial(u+2*d-1)//factorial(u)
    print("PASS moment rigidity, six terms, binomial differences")


def check_distance():
    for d in range(5, 200):
        c2, c3 = comb(d+1, 2), comb(d+2, 3)
        assert c2-d-1 > d
        assert c3-2*c2-d >= 0
        assert (c3-2*c2-d == 0) == (d == 5)
    print("PASS distance three estimates and equality case")


def check_vertex_jumps():
    """Reconstruct H by H^{-1}H=1, compare the two positions of each jump."""
    count = 0
    for d, s in product(range(3, 10), range(4, 12)):
        def c(n):
            return comb(n+d-1, d-1)

        for u in range(1, min(s, d)):
            for pos in range(d):
                m = [int(i == pos) for i in range(d)]
                corr = [(i*3+s+u) % 5-1 for i in range(d)]
                h = [[1]*d]
                for n in range(1, s+u+1):
                    row = []
                    for i in range(d):
                        val = sum((-1)**(k+1)*comb(d, k)*h[n-k][(i+k) % d]
                                  for k in range(1, min(n, d)+1))
                        if n >= s:
                            val += m[i]*h[n-s][(i+s) % d]
                        if n == s+u:
                            val -= corr[i]
                        row.append(val)
                    h.append(row)
                for i in range(d):
                    e = sum(c(a)*c(u-a)*m[(i+a) % d] for a in range(u+1))
                    assert h[-1][i]-c(s+u) == e-corr[i]
                count += 1
        # Opposite placements of the two linear relations.
        for u in range(s):
            assert sum(comb(a+d-2, d-2)*comb(u-a+d-2, d-2)
                       for a in range(u+1)) == comb(u+2*d-3, 2*d-3)
    print("PASS cyclic jumps with vertex support and two orientations", count)


if __name__ == "__main__":
    check_sizes()
    check_moments()
    check_distance()
    check_vertex_jumps()
