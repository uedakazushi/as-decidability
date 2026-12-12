"""Width-two tangent test at a (2,2,1) product over F_109.

Run with python3 -B code/verify_color_example.py. The six input blocks are
numeric data from uedakazushi/nc-p3@5fb0b8a, computations/verify_isolated_split_component.py,
certificate() at d=17, sqrt(-1)=33. Only this residue and the five-fold
tangent calculation are tested here, not AS regularity or characteristic zero.
"""
from collections import Counter
from itertools import chain, product

P = 109
FIVE = tuple(product(range(5), repeat=5))


def pivots(rows):
    basis = {}
    for v in rows:
        while v:
            i = min(v)
            a = v[i]
            if i not in basis:
                c = pow(a, -1, P)
                basis[i] = {j: c*x % P for j, x in v.items()}
                break
            for j, x in basis[i].items():
                y = (v.get(j, 0) - a*x) % P
                if y:
                    v[j] = y
                else:
                    v.pop(j, None)
    return basis


def kernel(rows, n):
    basis = pivots(rows)
    order = sorted(basis, reverse=True)
    for i in range(n):
        if i not in basis:
            v = {i: 1}
            for j in order:
                x = -sum(a*v.get(k, 0) for k, a in basis[j].items()) % P
                if x:
                    v[j] = x
            yield v


def split_tensor():
    # Each row lists one color word in lexicographic order of the four bits.
    blocks = {
        '0011': (55,54,38,38,38,71,54,54,55,54,38,38,71,38,55,55),
        '0101': (97,0,0,13,0,68,51,0,0,51,68,0,13,0,0,97),
        '0110': (1,0,0,0,0,0,1,0,0,1,0,0,0,0,0,1),
        '1010': (31,0,0,79,0,44,76,0,0,76,44,0,79,0,0,31),
        '1100': (55,71,54,71,55,71,54,71,71,54,38,54,38,55,71,55)}
    blocks['1001'] = blocks['0110']
    w = {tuple(2*int(c)+i for c, i in zip(colors, bits)): x
         for colors, row in blocks.items()
         for bits, x in zip(product(range(2), repeat=4), row) if x}
    # Slot 0 is fixed. The following 2 x 2 blocks identify the other slots
    # with it. Verify that the three adjacent relation spaces now coincide.
    frames = (((55,55,71,38), (55,71,55,38)),
              ((55,0,0,54), (23,0,0,86)),
              ((82,27,90,90), (66,2,66,107)))
    for p, pair in enumerate(frames, 1):
        for a, b, c, e in pair:
            assert (a*e - b*c) % P
        out = {}
        for word, x in w.items():
            color, bit = divmod(word[p], 2)
            for i in range(2):
                key = word[:p] + (2*color+i,) + word[p+1:]
                out[key] = (out.get(key, 0) + pair[color][2*i+bit]*x) % P
        w = {k: x for k, x in out.items() if x}
    relations = [cuts(w, 4, p)[1] for p in range(3)]
    assert all(len(pivots(col.copy() for col in r)) == 6 for r in relations)
    assert len(pivots(chain.from_iterable(relations))) == 6
    return w


def cuts(w, d, p):
    rows = [{} for _ in range(d*d)]
    cols = [{} for _ in range(d**(d-2))]
    for word, x in w.items():
        a, b, *tail = word[p:] + word[:p]
        i = d*a + b
        j = 0
        for c in tail:
            j = d*j + c
        rows[i][j] = cols[j][i] = x
    return rows, cols


def extend(w, q):
    # x z = z x, y z = q z y. Move z left one position at a time.
    out = {}
    for word, x in w.items():
        for p in range(4, -1, -1):
            out[word[:p]+(4,)+word[p:]] = x
            if p:
                x = -x*(q if word[p-1] >= 2 else 1) % P
    return out


def equations(w):
    # Linearized minors: left kernel times variation times right kernel.
    for p in range(5):
        rows, cols = cuts(w, 5, p)
        left, right = list(kernel(cols, 25)), list(kernel(rows, 125))
        assert (len(left), len(right)) == (15, 115)
        for u in left:
            for v in right:
                yield {FIVE[125*i+j][-p:]+FIVE[125*i+j][:-p]: a*b % P
                       for i, a in u.items() for j, b in v.items()}


def orbit(w):
    for p, i, j in product(range(5), repeat=3):
        yield {a[:p]+(j,)+a[p+1:]: x for a, x in w.items() if a[p] == i}


def color(word):
    return tuple(sum(i//2 == c for i in word) for c in range(3))


def check(q, extra=None):
    w = extend(split_tensor(), q)
    # Logarithmic derivative q*d/dq counts the Y letters to the right of z.
    velocity = {a: x*sum(i >= 2 for i in a[a.index(4)+1:]) % P
                for a, x in w.items()}
    velocity = {a: x for a, x in velocity.items() if x}

    def tested_rows():
        for row in equations(w):
            assert len(set(map(color, row))) == 1
            assert not sum(x*velocity.get(a, 0) for a, x in row.items()) % P
            yield row

    # Every orbit vector has a single color count as well.
    tangent = Counter(map(color, FIVE)) - Counter(map(color, pivots(tested_rows())))
    action = Counter(map(color, pivots(orbit(w))))
    assert tangent[2, 2, 1] == 40
    assert tangent == action + Counter({(2, 2, 1): 1}) + Counter(extra or {})
    assert sum(action.values()) == 119
    assert len(pivots(chain(orbit(w), [velocity]))) == 120
    for c in sorted(tangent):
        print(f"colors={c} tangent={tangent[c]} orbit={action[c]}")
    print(f"p={P} q={q} tangent={sum(tangent.values())} orbit=119 extra={tangent-action}")


if __name__ == '__main__':
    check(2)
    # Extra tangent weights of the width-two minors only. No lifting
    # or integrability claim follows from these special fibers.
    two_weights = {(3, 0, 2): 1, (0, 3, 2): 1}
    check(1, two_weights)
    check(P - 1, {**two_weights, (1, 1, 3): 1})
