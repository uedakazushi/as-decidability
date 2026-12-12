"""Exact finite checks for the mixed overlap and path formulas.

Run with python3 code/verify_resonance_paths.py. The wedge tests concern
generic points of identity components. The two signs are specializations
for checking the cubic coefficient only.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, groupby, permutations
from math import comb


def remainder(row, basis):
    row = row.copy()
    while row and (p := min(row)) in basis:
        a = row[p]
        for j, b in basis[p].items():
            row[j] = row.get(j, 0) - a*b
            if not row[j]:
                del row[j]
    return row


def span(rows):
    basis = {}
    for row in rows:
        v = remainder(row, basis)
        if v:
            p = min(v)
            basis[p] = {j: Fraction(a, v[p]) for j, a in v.items()}
    return basis


def weight(neg, pos):
    return {**dict.fromkeys(neg, -1), **Counter(pos)}


def wedges(d, g):
    # Work in exterior square of Q^d using g wedge (e_i - e_base).
    base, *others = [i for i in range(1, d+1) if g.get(i) != -1]
    for i in others:
        row = Counter()
        for j, a in g.items():
            for k, b in ((i, 1), (base, -1)):
                if j != k:
                    row[min(j, k), max(j, k)] += a*b if j < k else -a*b
        yield {k: a for k, a in row.items() if a}


def check_forced(d, weights, basis):
    letters = set(range(1, d+1))
    count = 0
    for n in (1, 2):
        for neg in combinations(letters, n):
            for pos in combinations_with_replacement(letters.difference(neg), n):
                g = weight(neg, pos)
                forced = all(not remainder(w, basis) for w in wedges(d, g))
                assert forced == (g in weights), (g, forced)
                count += forced
    assert count == len(weights)


def reduce_word(word, s, right):
    # t = u = 1. Always reduce the leftmost or always the rightmost descent.
    for k in ((1, 0) if right else (0, 1)):
        i, j = word[k:k+2]
        if i <= j:
            continue
        q = s if (i, j) == (4, 3) else 1
        terms = [((j, i), q)]
        if (i, j) in ((2, 1), (4, 3)):
            terms.append(((i+1, i+1), -q))
        result = Counter()
        for pair, coefficient in terms:
            child = word[:k] + pair + word[k+2:]
            for w, a in reduce_word(child, s, right).items():
                result[w] += coefficient*a
        return result
    return Counter({word: 1})


def check_mixed(d=6):
    weights = [weight((1, 2), (3, 3)), weight((3, 4), (5, 5))]
    basis = span(w for g in weights for w in wedges(d, g))
    assert len(basis) == 2*(d-3)
    check_forced(d, weights, basis)
    for s in (1, -1):
        # q_34 = s is the only possibly nontrivial upper entry.
        for i in range(1, d+1):
            mu = [s**(((i == 3)*g.get(4, 0) - (i == 4)*g.get(3, 0)) % 2)
                  for g in weights]
            assert mu == [1, s if i in (3, 4) else 1]
        for triple in combinations(range(1, d+1), 3):
            word = triple[::-1]
            diff = reduce_word(word, s, True)
            diff.subtract(reduce_word(word, s, False))
            expected = {(3, 5, 5): 2} if word == (4, 2, 1) and s == 1 else {}
            assert {w: a for w, a in diff.items() if a} == expected, (s, word, diff)
    print(f"d={d} rank={len(basis)} forced=2; 421 mixed coefficients (+,-) = (2,0)")


def diagram_type(outputs, subset):
    # Components of the selected edges are unoriented paths. Unused isolated
    # letters are determined by d and the other data, so only relabel outputs.
    runs = [tuple(outputs[i] for _, i in group)
            for _, group in groupby(enumerate(subset), key=lambda z: z[1]-z[0])]
    terminals = sorted({v for run in runs for pair in run for v in pair})

    def signature(images):
        labels = dict(zip(terminals, images))
        paths = []
        for run in runs:
            path = tuple(tuple(sorted((labels[a], labels[b]))) for a, b in run)
            paths.append(min(path, path[::-1]))
        return tuple(sorted(paths))

    return min(signature(p) for p in permutations(range(len(terminals))))


def check_path(outputs, m=5):
    # Path labels 1,...,n+1 and terminal labels n+2,...,d.
    n = len(outputs)
    d = n+1+m
    weights = [weight((i, i+1), pair) for i, pair in enumerate(outputs, 1)]
    lattice = span(weights)
    for i, j in combinations(range(1, d+1), 2):
        assert remainder({i: 1, j: -1}, lattice), (i, j)
    types = {}
    for size in range(n+1):
        for subset in combinations(range(n), size):
            runs = sum(i-1 not in subset for i in subset)
            basis = span(w for i in subset for w in wedges(d, weights[i]))
            target = comb(d-1, 2) - comb(d-1-size, 2) - runs
            assert len(basis) == target, (subset, len(basis), target)
            key = diagram_type(outputs, subset)
            assert types.setdefault(key, target) == target
            if size == n:
                check_forced(d, weights, basis)
    print(f"d={d} outputs={outputs} subsets={2**n} full rank={len(basis)} forced={n} types={len(types)}")
    return len(types)


if __name__ == "__main__":
    check_mixed()
    check_path([(6, 6), (8, 8), (7, 7), (9, 9)])
    check_path([(6, 7), (8, 8), (6, 7), (8, 9)])
