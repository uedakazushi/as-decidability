"""Exact checks of the three-letter certificates and their trace identities. Python 3, no dependencies."""
from collections import Counter
from math import prod
from itertools import combinations, combinations_with_replacement, permutations, product


def alternating(word):
    for permutation in permutations(word):
        inversions = sum(x > y for x, y in combinations(permutation, 2))
        yield permutation, (-1) ** inversions


def apply(vector, operation):
    output = Counter()
    for (state, word), coefficient in vector.items():
        if coefficient:
            for s, w, c in operation(state, word):
                output[s, w] += coefficient * c
    return output


def local(i, rule):
    def operator(state, word):
        for s, a, b, c in rule(state, *word[i:i+2]):
            yield s, word[:i] + (a, b) + word[i+2:], c
    return operator


def modified_swap(s, i, j):
    yield s, j, i, 1
    if (i, j) in [(0, 0), (0, 2), (2, 0)]:
        a, b = (1, 2) if i == j else (3, 4)
        yield s, a, b, 1
        yield s, b, a, -1


def check_braid():
    def braid(word, order):
        value = Counter({(0, word): 1})
        for i in order:
            value = apply(value, local(i, modified_swap))
        return value
    for word in product(range(5), repeat=3):
        v = braid(word, [0, 1, 0])
        v.subtract(braid(word, [1, 0, 1]))
        expected = Counter()
        if word == (0, 0, 0):
            for w, sign in alternating((1, 3, 4)):
                expected[0, w] = -2 * sign
        assert v == expected


# Q=diag(1,-1), C upper triangular in the state. The off-diagonal
# block sends 00 to 01-10. It does not commute with Q.
def action(s, i, j):
    q = (-1) ** s
    if i <= j:
        yield s, j, i, q
    else:
        yield s, j, i, 1
        yield s, i, j, q - 1
    if s == 1 and i == j == 0:
        yield 0, 0, 1, 1
        yield 0, 1, 0, -1


def normalize(j):
    def operator(s, word):
        yield s, word[:j] + tuple(sorted(word[j:])), 1
    return operator


def check_relations(d):
    for s, i, j in product(range(2), range(d), range(d)):
        v = Counter({(s, (i, j)): 1})
        assert apply(apply(v, local(0, action)), normalize(0)) == Counter(
            {(s, tuple(sorted((i, j)))): (-1) ** s})
        if i >= j:
            continue
        v[s, (j, i)] = -1
        v.update(apply(v, local(0, action)))
        assert not any(v.values())
        for k in range(d):
            x = Counter({(s, (i, j, k)): 1, (s, (j, i, k)): -1})
            for pos in (1, 0):
                x = apply(x, local(pos, action))
            assert not any(apply(x, normalize(1)).values())


def homotopy(v, j, n):
    if j < 0 or j >= n:
        return Counter()
    # Evaluate the suffix derivative from right to left.
    partial = v.copy()
    for i in reversed(range(j, n - 1)):
        partial = apply(partial, local(i, action))
        partial.update(v)
    # Expand T_j in decreasing order of the acted-on positions.
    out = Counter()
    for a in reversed(range(j + 1)):
        for (state, word), c in partial.items():
            out[state, word] += (-1) ** (j - a + state * a) * c
        if a:
            partial = apply(partial, local(a - 1, action))
    out = apply(out, normalize(j + 1))
    for i in range(j):
        assert not any(apply(out, local(i, lambda s, a, b:
            [(s, a, b, 1), (s, b, a, 1)])).values())
    return out


def check_contraction(d, limit):
    count = 0
    for n in range(1, limit + 1):
        for j in range(min(n, d) + 1):
            for s, subset, tail in product(range(2), combinations(range(d), j),
                                            combinations_with_replacement(range(d), n-j)):
                x = Counter({(s, w + tail): c for w, c in alternating(subset)})
                lhs = apply(homotopy(x, j, n), normalize(j))
                if j:
                    lhs.update(homotopy(apply(x, normalize(j-1)), j-1, n))
                scalar = n if s == 0 else n % 2
                assert lhs == Counter({key: scalar * c for key, c in x.items()})
                count += 1
    return count


def check_extension(d):
    """Rank for one successor at Q=1, C_p the flip on the commutative point.

    Vary the next D by h: Sym^2 -> wedge^2. For each input in X, project
    (I-flip_1)(I x h) to V x Sym^2, thereby killing Y. Work over Q.
    """
    from fractions import Fraction

    pairs = list(combinations(range(d), 2))
    inputs = [(i, j, k) for i, j in pairs for k in range(d)]
    pivots = {}
    for source, (a, b) in product(combinations_with_replacement(range(d), 2), pairs):
        column = Counter()
        for t, (i, j, k) in enumerate(inputs):
            for x, y, sign in ((i, j, 1), (j, i, -1)):
                if tuple(sorted((y, k))) != source:
                    continue
                for u, v, c in ((a, b, sign), (b, a, -sign)):
                    column[t, x, min(u, v), max(u, v)] += Fraction(c)
                    column[t, u, min(x, v), max(x, v)] -= Fraction(c)
        while True:
            column = Counter({key: c for key, c in column.items() if c})
            assert column
            key = min(column)
            lead = column[key]
            if key not in pivots:
                pivots[key] = {r: c / lead for r, c in column.items()}
                break
            for r, c in pivots[key].items():
                column[r] -= lead * c
    assert len(pivots) == d*d*(d*d-1)//4
    return len(pivots)



def check_top(d, q, rule):
    # Check the two crossings on every coefficient of the top tensor.
    letters = tuple(range(d))
    top = list(alternating(letters))
    cyclic = (-1) ** (d - 1)
    g = []
    for i in letters:
        initial = Counter({(0, w + (i,)): c for w, c in top})
        moved = initial
        for j in reversed(letters):
            moved = apply(moved, local(j, rule))
        column = [cyclic * moved[0, (j,) + letters] for j in letters]
        assert moved == Counter({(0, (j,) + w): cyclic * column[j] * c
                                 for j in letters for w, c in top})
        g.append(column)
        for j in letters:
            moved = apply(moved, local(j, rule))
        assert moved == Counter({key: q ** (d + 1) * c for key, c in initial.items()})

    # The matrix is stored by columns. Sum principal minors on exterior powers.
    def qint(n):
        return sum(q**r for r in range(n))

    for j in range(d + 1):
        trace = sum(sign * prod(cyclic * g[i][k] for i, k in zip(indices, perm))
                    for indices in combinations(letters, j)
                    for perm, sign in alternating(indices))
        factorial = prod(qint(r + 1) for r in range(j))
        assert trace * factorial == (q ** (j * (j + 1) // 2)
                                     * prod(qint(d - r) for r in range(j)))
        if factorial:
            assert trace == sum(q ** sum(indices)
                                for indices in combinations(range(1, d + 1), j))

    def simultaneous(s, i, j):
        for a, b in product(letters, repeat=2):
            yield s, a, b, g[i][a] * g[j][b]

    for i, j in product(letters, repeat=2):
        word = Counter({(0, (i, j)): 1})
        x, y = local(0, simultaneous), local(0, rule)
        assert apply(apply(word, x), y) == apply(apply(word, y), x)


def hecke(q):
    def operator(s, i, j):
        if i <= j:
            yield s, j, i, q
        else:
            yield s, j, i, 1
            yield s, i, j, q - 1
    return operator


def check_scalar_period():
    for d in range(2, 6):
        for q in (-2, -1, 1, 2):
            check_top(d, q, hecke(q))
    check_top(5, 1, modified_swap)
    print("tc-period, tc-trace: 16 scalar examples and non-braid example OK")



if __name__ == "__main__":
    check_braid()
    check_relations(3)
    total = check_contraction(3, 8)
    print("tc-not-braid: 125 words OK")
    print(f"tc-main: d=3, N=1..8, {total} basis vectors OK")
    print("tc-edge: d=2..6, ranks", [check_extension(d) for d in range(2, 7)])
    check_scalar_period()
