"""fct-main, ffr-main の仮定下の初回上端の上界。候補や分数環の判定器ではない。"""

from argparse import ArgumentParser
from functools import lru_cache
from math import comb, factorial


def constants(d, length):
    if d < 4 or length < 1:
        raise ValueError("d >= 4, length >= 1")
    k = d - 2
    delta = d * length * comb(d, 2)
    start = 16 * 2**(d-1) + 3 * 2**(d-2) + 4**(d-1)
    residual = start * (2*d + factorial(d-1) * d * 3**(d-2))
    upper = 2*d*d * 2**d * residual**2
    denominator = 4**(d-1) * factorial(d-1) * (32*d*k*delta)**k
    return start, residual, upper, denominator


def cutoff(d, length):
    _, _, upper, denominator = constants(d, length)
    j = upper * denominator
    h = max(3, (16*d-1).bit_length())
    while 2**h <= j * (1+h)**2:
        h += 1
    return h, 2**h


def loop_sum(d, n):
    """g(n) を前進差分のNewton展開で計算する。"""
    row = [comb(i*d+d-1, d-1) for i in range(d)]
    total = 0
    for i in range(1, d+1):
        total += comb(n+1, i) * row[0]
        row = [b-a for a, b in zip(row, row[1:])]
    return total


@lru_cache(maxsize=128)
def expansion_bound(d, length):
    """ffr-finite の n_0 と左右それぞれの拡大次数の上界。"""
    if d < 4 or length < 1:
        raise ValueError("d >= 4, length >= 1")
    n = 2
    while True:
        dim = loop_sum(d, n)
        diff = comb((n+1)*d+d-1, d-1)
        if dim**d > (d*length)**d * diff**(d+1):
            return n, dim
        n *= 2


def filtered_cutoff(d, length, depth):
    if not 2 <= depth <= d-2:
        raise ValueError("2 <= h <= d-2")
    _, bound = cutoff(d, length)
    if depth <= 3:
        return bound
    n, _ = expansion_bound(d, length)
    return max(bound, (n+1)*d+1)


def check_packing(d, s, p):
    """pk-paths の g=L=1 の場合。直和の基底でなく各段階の個数を計算。"""
    start, residual, _, _ = constants(d, 1)

    def c(n):
        return comb(n+d-1, d-1)

    j = 1 << ((s//8).bit_length()-1)
    weight = 0
    filled = [0] * d
    while j >= d:
        assert c(p) - weight <= start * j * s**(d-2)
        gap = c(p-j-1) - c(j) - weight
        count = 0 if gap < 0 else gap // c(j+1) + 1
        assert count <= start * factorial(d-1) * s**(d-2) // j**(d-2)
        weight += count * c(j+1)
        assert weight + c(j) > c(p-j-1)
        for a in range(d):
            filled[a] += count * c(j-a)
        j //= 2
    for a in range(d):
        assert 0 <= c(p-a)-filled[a] <= residual * s.bit_length() * s**(d-2)


def verify():
    cases = packings = 0
    for d in range(4, 21):
        for n in range(2*d+5):
            assert loop_sum(d, n) == sum(comb(i*d+d-1, d-1) for i in range(n+1))
        for length in (1, 2, 11, 1000):
            h, s = cutoff(d, length)
            _, _, upper, denominator = constants(d, length)
            assert 2**(h-1) <= upper * denominator * h**2
            # 二進区間の左端での上界と下界を異なる式で検算。
            for shift in (0, 1, 10):
                first = s << shift
                u = first // 2
                n = first // (8*d)
                k = d - 2
                delt = d * length * comb(d, 2)
                assert u - 2*(d-1) - n*d >= first//4
                assert (comb(first//4+d-1, d-1) * (2*k*delt+n)**k
                        > upper * first.bit_length()**2 * first**(2*d-4)
                        * (2*k*delt)**k)
            n0, dim = expansion_bound(d, length)
            n = 2
            while n <= n0:
                g = loop_sum(d, n)
                inc = loop_sum(d, n+1)-g
                assert (g**d > (d*length*inc)**d * inc) == (n == n0)
                n *= 2
            assert dim == g
            for depth in range(2, d-1):
                b = filtered_cutoff(d, length, depth)
                assert b == (s if depth <= 3 else max(s, (n0+1)*d+1))
            cases += 1
        for s in (16*d, 16*d+1, 32*d-1, 65*d+3, 65535):
            total = s + s//2
            for p in (total//2, (total+1)//2):
                check_packing(d, s, p)
                packings += 1
    print(f"integer checks: {cases} cutoffs, {packings} dyadic packings")
    for d in (4, 5, 6, 10):
        h, _ = cutoff(d, 1)
        n, _ = expansion_bound(d, 1)
        print(f"d={d} L=1: N=2^{h}, n0=2^{n.bit_length()-1}")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("values", nargs="*", type=int, help="d L")
    parser.add_argument("--depth", type=int, help="h in ffr-main")
    args = parser.parse_args()
    if args.depth is not None:
        if len(args.values) != 2:
            parser.error("supply d L when specifying --depth")
        print(f"N_hat={filtered_cutoff(*args.values, args.depth)}")
    elif not args.values:
        verify()
    elif len(args.values) == 2:
        exponent, bound = cutoff(*args.values)
        print(f"N=2^{exponent}={bound}")
    else:
        parser.error("supply d L or no arguments for verification")
