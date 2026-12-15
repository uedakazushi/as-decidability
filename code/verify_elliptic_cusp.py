"""Exact arithmetic in foc-unit, foc-growth and fore-no. No analytic tests."""
from functools import lru_cache
from itertools import product
from math import comb, gcd


def weight(n, k):
    return [0] + [n - (a * k) % n - a for a in range(1, n)]


def degree(n, k):
    row = [(a * k) % n for a in range(1, n)]
    count = sum(x < y for i, x in enumerate(row) for y in row[i + 1:])
    top, rem = divmod(n * n * count, 3)
    assert not rem
    gamma = weight(n, k)
    assert sum(gamma) == 0
    assert all(gamma[a] == -gamma[-a] for a in range(1, n))
    assert n * sum((n-a) * gamma[a] for a in range(1, n)) == top
    assert (top == 0) == (k == n-1)
    return top


def check_theta(n):
    # Twice n times the q-order in the coefficient of a mixed term.
    theta = [a * (a - n) for a in range(n)]
    for b, c in product(range(1, n), repeat=2):
        if b + c == n:
            continue
        gap = theta[(b+c) % n] - theta[b] - theta[c]
        assert gap == 2 * (b*c if b+c < n else (n-b)*(n-c))
        assert gap >= 2


def check_paths(n):
    # Normalize the top degree and M to one; recover both degree and sign.
    def choose(r):
        return comb(n-3, r) if 0 <= r <= n-3 else 0

    v = [3 * choose(i-2) + choose(i-3) for i in range(n+1)]
    assert all(v[i]+v[-i-1] == comb(n, i) for i in range(n+1))
    h = [comb(m+n-1, n-1) for m in range(2*n+5)]
    b = [0]
    for m in range(1, len(h)):
        b.append(sum((-1)**(r+1) * (h[m-r]*v[r] + comb(n, r)*b[m-r])
                     for r in range(1, min(n, m)+1)))
        exact = (3 * comb(m+n, n+2) - comb(m+n-1, n+2))
        assert b[m] == -exact


def count_vectors(n, m):
    if n == 1:
        yield (m,)
    else:
        for a in range(m+1):
            for rest in count_vectors(n-1, m-a):
                yield (a,) + rest


def inspect_words(n, k):
    gamma = weight(n, k)

    @lru_cache(None)
    def extreme(counts):
        if not any(counts):
            return (0, 0)
        pairs = []
        for a, c in enumerate(counts):
            if c:
                rest = counts[:a] + (c-1,) + counts[a+1:]
                gain = sum(gamma[a-b] * counts[b] for b in range(a))
                lo, hi = extreme(rest)
                pairs.append((lo+gain, hi+gain))
        return min(p[0] for p in pairs), max(p[1] for p in pairs)

    top = degree(n, k)
    lo, hi = extreme((1,)*n)
    assert lo == 0 and n*(hi-lo) == top
    for m in range(2, 10):
        width = 0
        for counts in count_vectors(n, m):
            lo, hi = extreme(counts)
            width += hi-lo
            assert lo <= 0 <= hi
        path_degree = top * (3*comb(m+n, n+2) - comb(m+n-1, n+2))
        assert n * width <= path_degree
    for w in product(range(n), repeat=4):
        def value(word):
            return sum(gamma[a-b] for i, a in enumerate(word)
                       for b in word[i+1:] if a > b)
        for i in range(3):
            if w[i] > w[i+1]:
                rev = w[:i] + (w[i+1], w[i]) + w[i+2:]
                assert value(w) - value(rev) == gamma[w[i]-w[i+1]]
    extreme.cache_clear()


if __name__ == "__main__":
    total = small = 0
    for n in range(3, 101):
        check_theta(n)
        check_paths(n)
        for k in range(1, n):
            if gcd(n, k) == 1:
                degree(n, k)
                total += 1
                if n <= 9:
                    inspect_words(n, k)
                    small += 1
    print(f"PASS {total} coprime pairs n=3..100; {small} word tests n=3..9, m<=9")
