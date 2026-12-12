"""Exact ranks over F_109 used in the isolated factor lemma."""
from verify_color_example import split_tensor, cuts, pivots, P
from itertools import product
w = split_tensor()
rels = list(pivots(cuts(w, 4, 0)[1]).values())


def quot(n):
    """Quotient of words of length n by every insertion of a relation."""
    rows = [{(i * 16 + a) * 4 ** (n - 2 - k) + j: v for a, v in r.items()} for k in range(n - 1) for i in range(4 ** k) for j in range(4 ** (n - 2 - k)) for r in rels]
    b = pivots(rows)

    def red(u):
        if u not in b:
            return {u: 1}
        o = {}
        for a, v in b[u].items():
            if a != u:
                for i, x in red(a).items():
                    o[i] = (o.get(i, 0) - v * x) % P
        return {i: x for i, x in o.items() if x}
    return ([u for u in range(4 ** n) if u not in b], red)


# Independent left and right multiplication columns, one bidegree at a time.
for n in (1, 2):
    src, _ = quot(n)
    tgt, red = quot(n + 1)
    assert (len(src), len(tgt)) == ((4, 10), (10, 20))[n - 1]
    for a in range(n + 1):
        sub = [u for u in src if sum((u // 4 ** j % 4 >= 2 for j in range(n))) == a]
        assert len(sub) == (a+1)*(n-a+1)
        for c in (0, 1):

            def row(u, k):
                return {(x, y): v for x in range(2 * c, 2 * c + 2) for y, v in red(4 * u + x if k else x * 4 ** n + u).items()}
            assert 2 * len(sub) == len(pivots((row(u, k) for k in range(2) for u in sub)))
            print('product', n - a, a, c, 2 * len(sub))

# Independent contractions on both sides of each mixed relation.
S = [r for r in rels if all(k // 8 != k % 4 // 2 for k in r)]
for j in (0, 1):
    rows = []
    for side in (0, 1):
        for x in range(2 * j, 2 * j + 2):
            rows.append({(i, divmod(k, 4)[1 - side]): a for i, r in enumerate(S) for k, a in r.items() if divmod(k, 4)[side] == x})
    assert len(S) == len(pivots(rows)) == 4

# Change the color in one position, then use the degree-two quotient.
_, red = quot(2)
for j in (0, 1):
    rows = []
    for side in (0, 1):
        for x in range(2 * j, 2 * j + 2):
            for y in range(2 - 2 * j, 4 - 2 * j):
                o = {}
                for i, r in enumerate(S):
                    for k, a in r.items():
                        if divmod(k, 4)[side] == x:
                            for v, b in red(k + (y - x) * 4 ** (1 - side)).items():
                                o[i, v] = (o.get((i, v), 0) + a * b) % P
                rows.append({k: a for k, a in o.items() if a})
    assert len(pivots(rows)) == 8
    print('contraction 4, change of color 8', j)

# Two independent replacements of a letter by a quadratic expression
# in the four mixed relations, modulo the degree-three relations.
b2, _ = quot(2)
_, red = quot(3)
for a in range(-1, 3):
    rows = []
    for side in (0, 1):
        for x in range(4):
            for y in b2:
                # The added number of Y letters is a.
                if y // 8 + (y % 4) // 2 - x // 2 != a:
                    continue
                o = {}
                for i, r in enumerate(S):
                    for k, b in r.items():
                        if divmod(k, 4)[side] != x:
                            continue
                        word = (k // 4) * 16 + y if side else y * 4 + k % 4
                        for v, h in red(word).items():
                            o[i, v] = (o.get((i, v), 0) + b * h) % P
                rows.append({k: v for k, v in o.items() if v})
    rank = len(pivots(rows))
    assert (len(rows), rank) == ((28, 20) if a in (0, 1) else (12, 12))
    print("quadratic replacement", 1 - a, a, len(rows), rank)

# Independently compare the six quadratic relations to the characteristic
# zero presentation, reduced at e=17, i=33. See verify_isolated_extension.py.
def compare_model():
    from verify_isolated_extension import RX, RY, F, modulus, e, i, reduce

    def residue(x):
        a, b = reduce(x).subs({e: 17, i: 33}).as_numer_denom()
        return int(a)*pow(int(b), -1, P) % P

    from verify_isolated_extension import b as bell_b, c as bell_c
    assert [residue(t)**2 % P for t in (bell_b, bell_c, e)] == [80, 100, 71]
    assert modulus.subs(e, 17) % P == (33*33 + 1) % P == 0
    model = []
    for j, matrix in enumerate((RX, RY)):
        model.append({4*(2*j+a)+2*j+b: residue(matrix[a, b])
                      for a, b in product(range(2), repeat=2)})
    for a, b in product(range(2), repeat=2):
        r = {4*a+2+b: 1}
        for h, k in product(range(2), repeat=2):
            r[4*(2+h)+k] = -residue(F[2*h+k, 2*a+b]) % P
        model.append({t: c for t, c in r.items() if c})
    assert len(pivots(model)) == len(pivots(rels)) == len(pivots(model+rels)) == 6
    print("Exact model and residue agree.")


compare_model()
