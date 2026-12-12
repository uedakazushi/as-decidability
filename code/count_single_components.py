"""Single-letter component counts from Burnside's formula and the graph model."""
from collections import Counter
from math import comb, factorial, gcd, prod


def partitions(n, smallest=1):
    if not n:
        yield ()
    for i in range(smallest, n+1):
        for p in partitions(n-i, i):
            yield (i,)+p


def size(p):
    return factorial(sum(p)) // prod(i**c*factorial(c) for i, c in Counter(p).items())


def links(p, t):
    return sum(gcd(i, j) for i in p for j in t)


def free_dd(p):
    return (sum((i-1)//2 for i in p)
            + sum(gcd(p[r], i) for s, i in enumerate(p) for r in range(s)))


def count(s):
    total = 0
    for k in range(s+1):
        for b in range(s-k+1):
            h = s-k-b
            m = 1 if (b, h) == (0, 1) else 11
            numerator = sum(size(p)*size(t)*size(u)*4**len(p)*m**len(u)
                            *3**(free_dd(p)+2*links(p, t)+links(p, u))
                            for p in partitions(k)
                            for t in partitions(b)
                            for u in partitions(h))
            c, rem = divmod(numerator, factorial(k)*factorial(b)*factorial(h))
            assert rem == 0
            total += c
    return total


if __name__ == "__main__":
    for s in range(1, 11):
        c = count(s)
        print(s, c)
        assert c >= (5 if s == 1 else comb(s+8, 8))
