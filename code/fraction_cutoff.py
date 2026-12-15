"""fct-main の仮定下の初回上端の上界。候補や分数環の判定器ではない。"""

from argparse import ArgumentParser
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
                assert u - (d-1) - n*d >= first//4
                assert (comb(first//4+d-1, d-1) * (2*k*delt+n)**k
                        > upper * first.bit_length()**2 * first**(2*d-4)
                        * (2*k*delt)**k)
            cases += 1
        for s in (16*d, 16*d+1, 32*d-1, 65*d+3, 65535):
            total = s + s//2
            for p in (total//2, (total+1)//2):
                check_packing(d, s, p)
                packings += 1
    print(f"integer checks: {cases} cutoffs, {packings} dyadic packings")
    for d in (4, 5, 6, 10):
        h, _ = cutoff(d, 1)
        print(f"d={d} L=1: N=2^{h}")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("values", nargs="*", type=int, help="d L")
    args = parser.parse_args()
    if not args.values:
        verify()
    elif len(args.values) == 2:
        exponent, bound = cutoff(*args.values)
        print(f"N=2^{exponent}={bound}")
    else:
        parser.error("supply d L or no arguments for verification")
