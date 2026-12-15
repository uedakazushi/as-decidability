"""Integer checks of fodeg-main, independently accumulating the graded layers."""
from math import comb, gcd


def count(n, k):
    word = [k * i % n for i in range(1, n)]
    p, q = n - k, k
    assert word[-1] == p
    assert [v for v in word if v < p] == [q * i % p for i in range(1, p)]
    assert [v - p for v in word if v > p] == [
        -p * i % q for i in range(1, q)]
    return sum(x < y for i, x in enumerate(word) for y in word[i + 1:])


def sum_squares(length, first, step):
    return (length * first**2 + length * (length - 1) * first * step
            + length * (length - 1) * (2 * length - 1) // 6 * step**2)


def layers(n, k, minus, plus):
    p, q = n - k, k
    N = p * q
    degree = [0] * (n + 1)
    for j in range(q + 1):
        d_plus = (n * p)**2 * plus[j]
        twist_plus = n * N * p * sum_squares(j, 0, 1 - p)
        r_plus = comb(q, j)
        for b in range(p + 1):
            d_minus = (n * q)**2 * minus[b]
            twist_minus = n * N * q * sum_squares(b, j * (1 - p), q + 1)
            r_minus = comb(p, b)
            degree[j + b] += (r_minus * d_plus + r_plus * d_minus
                              + r_minus * r_plus * (twist_minus - twist_plus))
    assert all(v % N**2 == 0 for v in degree)
    return [v // N**2 for v in degree]


def check(limit):
    degrees = {(1, 0): [0, 0]}
    counts = {(1, 0): 0}
    for n in range(2, limit + 1):
        for k in range(1, n):
            if gcd(n, k) != 1:
                continue
            p, q = n - k, k
            left = p, q % p
            right = q, -p % q
            b = layers(n, k, degrees[left], degrees[right])
            pairs = count(n, k)
            assert 2 * (pairs - counts[left] - counts[right]) == (p-1)*(q+1)
            assert 3 * b[-1] == n**2 * pairs == b[2]
            assert (b[-1] == 0) == (k == n - 1)
            assert (b[2] == comb(n, 2) * n * (n - 2)) == (k == 1)
            if n >= 3:
                expected = [0] * (n + 1)
                for i in range(n - 2):
                    expected[i + 2] += 3 * b[-1] * comb(n - 3, i)
                    expected[i + 3] += b[-1] * comb(n - 3, i)
                assert b == expected
            assert all(b[i] + b[n-i] == comb(n, i) * b[n]
                       for i in range(n + 1))
            degrees[n, k] = b
            counts[n, k] = pairs
    print(f"PASS {len(degrees)-1} coprime pairs through {limit}, all layers")
    for pair in [(3, 1), (4, 1), (5, 2), (7, 3)]:
        print(pair, degrees[pair])


if __name__ == "__main__":
    check(100)
