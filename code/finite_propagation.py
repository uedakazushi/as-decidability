"""fp-height, fp-test の比較幅を整数で計算する。候補の判定器ではない。

引数 delta には曲線への関係束の Plücker 次数の既知の上界を与える。
普遍族での Segre 次数の消去計算は含まない。model の delta=1 は検算用。
"""

from argparse import ArgumentParser
from math import comb


def comparison(d, w, m, delta, *, five=False):
    if d < 3 or w < 1 or m < 0 or delta < 1:
        raise ValueError("d >= 3, w >= 1, m >= 0, delta >= 1")
    n = (d + 1) // 2
    length = 1 << (2 * n - 2)
    width = w + d - 1 + max(w, d - 1) + m
    if five:
        if d != 5:
            raise ValueError("tpw-five requires d=5")
        width = (2*d+1) * (2*w + d + m)
    c = [comb(i + d - 1, d - 1) for i in range(width + 1)]
    heights = [0, 0]
    for i in range(2, width + 1):
        p = i // 2
        q = i - p
        heights.append(c[q] * heights[p] + c[p] * heights[q]
                       + delta * (c[p] * c[q] - c[i]))
    bound = max(1, max(heights))
    # 印・切れ目・二個以上の連続ブロックの選択を別々に数える。
    count = (comb(length, n) * comb(length - 1, n - 1)
             * comb(n, 2) * comb(length, 3))
    extra = (length - 1) * (d - 1) + count * bound * m
    steps, lhs, rhs, test = 0, bound, 1, width
    while lhs >= rhs:
        steps += 1
        lhs *= n
        rhs *= n + 1
        test = length * test + extra
    return dict(W=width, R=bound, D=count, a=steps, F=test,
                columns=[3] + list(range(4, 2 * n, 2)))


def verify():
    total = 0
    for d in range(3, 17):
        n = (d + 1) // 2
        length = 4 ** (n - 1)
        for w in [1, d, 2 * d + 1, 128]:
            for m in [0, 1, 7]:
                for delta in [1, 13]:
                    data = comparison(d, w, m, delta)
                    width, bound, steps = data["W"], data["R"], data["a"]
                    assert bound * n**steps < (n + 1)**steps
                    assert bound * n**(steps - 1) >= (n + 1)**(steps - 1)
                    extra = (length - 1) * (d - 1) + data["D"] * bound * m
                    assert data["F"] == (width * length**steps
                                        + extra * ((length**steps - 1) // (length - 1)))
                    # fp-drop の許す最大の整数指数を反復する。
                    current = bound
                    for _ in range(steps):
                        current = current * n // (n + 1)
                    assert current == 0
                    b = w + m
                    shift = 2 * d * (b + 1)
                    assert 2 * comb(shift + d - 1, d - 1) > comb(shift + b + d, d - 1)
                    total += 1
                    if d == 5:
                        tpw = comparison(d, w, m, delta, five=True)
                        assert tpw["W"] == 11 * (2*w + 4 + m + 1)
                        assert tpw["a"] >= steps and tpw["F"] >= data["F"]
                        assert tpw["columns"] == [3, 4]
    print(f"integer checks: {total} cases, including 24 tpw-five comparisons")
    print("model d=5 w=4 m=0 delta=1", comparison(5, 4, 0, 1))


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--five", action="store_true",
                        help="use tpw-five without the high homology hypothesis")
    parser.add_argument("values", type=int, nargs="*", help="d w m delta")
    args = parser.parse_args()
    if not args.values:
        verify()
    elif len(args.values) == 4:
        print(comparison(*args.values, five=args.five))
    else:
        parser.error("supply d w m delta or no arguments for verification")
