"""Recover an indexed isomorphism with prescribed odd positions (edge-minors).

Inputs to recover(d, w, target, fixed) are promised projective Q_d tensors.
A tensor is a sparse dict {tuple of d zero-based slot indices: rational}.
fixed[j] is a rational d-by-d matrix acting on columns for each odd j<d-1.
Return a tuple of invertible matrices taking w to target, or None when this
prescription has no extension. This does not search the space of prescriptions
or test Koszulness. Invalid candidate tensors are outside the specification.

Run this file to exercise the exact rational tests. Requires SymPy.
"""
from itertools import permutations

from sympy import Matrix, Rational, eye, zeros


def rational_tensor(d, tensor):
    result = {}
    for word, value in tensor.items():
        if len(word) != d or any(i not in range(d) for i in word):
            raise ValueError("Invalid tensor index")
        if isinstance(value, float):
            raise TypeError("Use exact rational coefficients")
        value = Rational(value)
        if value:
            result[word] = value
    return result


def act(tensor, position, matrix):
    """Change one column-vector slot, collecting terms exactly."""
    result = {}
    for word, value in tensor.items():
        for i, coefficient in enumerate(matrix[:, word[position]]):
            if coefficient:
                index = word[:position] + (i,) + word[position + 1:]
                result[index] = result.get(index, 0) + coefficient * value
    return {k: v for k, v in result.items() if v}


def edge_basis(d, tensor, j):
    """Independent columns of the two-letter flattening as d-by-d arrays."""
    columns = {}
    for word, coefficient in tensor.items():
        key = word[:j] + word[j + 2:]
        if key not in columns:
            columns[key] = zeros(d * d, 1)
        columns[key][d * word[j] + word[j + 1]] = coefficient
    basis = Matrix.hstack(*columns.values()).columnspace()
    if len(basis) != d * (d - 1) // 2:
        raise ValueError("Wrong edge rank")
    return [v.reshape(d, d) for v in basis]


def block(d, source, target, j, unknown, known):
    """Rows of the system for one edge, without computing high-degree minors."""
    basis = edge_basis(d, source, j)
    other = edge_basis(d, target, j)
    annihilator = Matrix.hstack(*(v.reshape(d * d, 1) for v in other)).T.nullspace()
    rows = []
    for v in basis:
        for vec in annihilator:
            dual = vec.reshape(d, d)
            # Frobenius pairing with g_j v g_{j+1}^t.
            row = dual * known * v.T if j == unknown else dual.T * known * v
            rows.append(list(row))
    return Matrix(rows)


def recover(d, w, target, fixed):
    if d < 3 or set(fixed) != set(range(1, d - 1, 2)):
        raise ValueError("Specify every odd position below d-1, with d >= 3")
    source = rational_tensor(d, w)
    target = rational_tensor(d, target)
    maps = {i: Matrix(g) for i, g in fixed.items()}
    for g in maps.values():
        if g.shape != (d, d) or not all(c.is_Rational for c in g) or not g.det():
            raise ValueError("Expected invertible rational matrices")
    for i in range(0, d - 1, 2):
        rows = []
        if i:
            rows.append(block(d, source, target, i - 1, i, maps[i - 1]))
        if i < d - 2:
            rows.append(block(d, source, target, i, i, maps[i + 1]))
        kernel = Matrix.vstack(*rows).nullspace()
        if len(kernel) != 1:
            return None
        g = kernel[0].reshape(d, d)
        if not g.det():
            return None
        maps[i] = g
    changed = source
    for i in range(d - 1):
        changed = act(changed, i, maps[i])
    prefixes = sorted({word[:-1] for t in (changed, target) for word in t})
    # The last matrix acts on vectors with a fixed prefix. Use d independent
    # vectors, then check every coefficient, including zero entries.
    factors = [Matrix(d, len(prefixes),
                      lambda i, j: t.get(prefixes[j] + (int(i),), 0))
               for t in (changed, target)]
    left, right = factors
    pivots = list(left.rref()[1])
    if len(pivots) != d:
        raise ValueError("Wrong last flattening rank")
    last = right[:, pivots] * left[:, pivots].inv()
    if not last.det() or last * left != right:
        return None
    return tuple(maps[i] for i in range(d - 1)) + (last,)


def self_test():
    for d in (3, 4, 5, 6):
        for q in (1, 2):
            w = {p: (-q) ** sum(a > b for j, b in enumerate(p) for a in p[:j])
                 for p in permutations(range(d))}
            target = w
            gs = []
            for i in range(d):
                g = eye(d)
                g[i, (i + 1) % d] = Rational(i + 2, i + 1)
                g[(i + 1) % d, (i + 1) % d] = -1
                gs.append(g)
                target = act(target, i, g)
            fixed = {j: gs[j] for j in range(1, d - 1, 2)}
            ans = recover(d, w, target, fixed)
            if ans is None:
                raise ArithmeticError("Lost a known extension")
            for g, actual in zip(gs, ans):
                ratio = actual * g.inv()
                if ratio != ratio[0, 0] * eye(d):
                    raise ArithmeticError("Wrong projective extension")
            if d >= 5 or q == 2:
                wrong = dict(fixed)
                wrong[1] = eye(d)
                if recover(d, w, target, wrong) is not None:
                    raise ArithmeticError("Unexpected extension")
            print(f"d={d}, q={q}: exact extension checks passed")


if __name__ == "__main__":
    self_test()
