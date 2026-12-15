"""Exact check of rcu-delta on all seven nonempty sets of cuts at width 4.

The standard values are calculated with sorted words in four variables.
For the two Klein parameters we independently reduce every merged pair of
blocks and compute the common kernel over Q.  This tests individual widths,
not an all-degree Koszul criterion.
"""

from itertools import combinations, combinations_with_replacement, product

import sympy as sp

from verify_klein_boundary import color, input_at, point
from verify_klein_early_obstruction import PARAMETER


def top_kernel(cuts, basis, multiply, start):
    ends = (0,) + cuts + (4,)
    starts = tuple((start + x) % 4 for x in ends[:-1])
    spaces = [basis(p, b - a) for p, a, b in zip(starts, ends, ends[1:])]
    rows = {}
    columns = 0
    for blocks in product(*spaces):
        for j in range(len(cuts)):
            for word, scalar in multiply(starts[j], blocks[j] + blocks[j + 1]):
                key = (j, blocks[:j], word, blocks[j + 2:])
                rows.setdefault(key, {})[columns] = scalar
        columns += 1
    matrix = sp.MutableSparseMatrix(len(rows), columns, {
        (row, col): value for row, entries in enumerate(rows.values())
        for col, value in entries.items()
    })
    return columns - matrix.to_DM().rank()


def klein(value):
    _, relations = input_at(value)
    bases, image = point.paths(relations, 4)

    def basis(p, n):
        return [w for h in range(4) for w in bases[p, n, h]]

    def multiply(p, w):
        return [(v, a) for v, a in zip(bases[p, len(w), color(w)], image(p, w)) if a]

    return basis, multiply


def check():
    def basis(p, n):
        return list(combinations_with_replacement(range(4), n))

    def multiply(p, word):
        return [(tuple(sorted(word)), 1)]

    cuts = [c for r in range(1, 4) for c in combinations(range(1, 4), r)]
    standard = [top_kernel(c, basis, multiply, 0) for c in cuts]
    print("cuts", cuts, "standard", standard)
    for value, expected in ((PARAMETER, [-1] * 3 + [1] * 3 + [0]),
                            (sp.Rational(1, 2), [0] * 7)):
        data = klein(value)
        for p in range(4):
            delta = [top_kernel(c, *data, p) - a for c, a in zip(cuts, standard)]
            assert delta == expected, (value, p, delta)
        print(value, "four starts", expected)


if __name__ == "__main__":
    check()
