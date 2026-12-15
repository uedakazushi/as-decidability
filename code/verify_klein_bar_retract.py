#!/usr/bin/env python3
"""Exact bar-cycle and cocycle pairings at the fifth Klein fiber.

All tests are over QQ after a change of arrow basis over the biquadratic
field of the rank-two point.  Physical widths count an E_2 slot twice.
Indices of letters and of matrix rows/columns start at zero.
"""

from itertools import product
import json
from time import perf_counter

import sympy as sp
from flint import fmpq, fmpq_mat

from verify_klein_boundary import input_at
from verify_klein_free_corner import input_data

eye = sp.eye
kron = sp.kronecker_product


def rational_rank(matrix):
    entries = [fmpq(int(x.p), int(x.q)) for x in matrix]
    return fmpq_mat(matrix.rows, matrix.cols, entries).rank()


def kernel(matrix):
    """Columns of a rational nullspace basis."""
    return matrix.to_DM().nullspace().to_Matrix().T


def input_matrices():
    value, position, (a, b), _, _, y, line = list(input_data())[-1]
    assert value == sp.Rational(36107, 31164) and position == 1
    u, v = sp.sqrt(a), sp.sqrt(b)
    change = sp.diag(1, u*v, u, v)
    line = change.inv()*line*change[:2, :2]
    y = change.inv()*y
    tensor, _ = input_at(value)
    flip = [4*j+i for i, j in product(range(4), repeat=2)]
    relations = []
    for part in (tensor, tensor.T):
        raw = kron(change, change)*part[:, part.rref()[1]]
        scale = sp.diag(*[1/next(x for x in raw.col(i) if x)
                          for i in range(raw.cols)])
        normalized = raw*scale
        relations.extend((normalized, normalized[flip, :]))
    assert all(x.is_Rational for m in relations+[line, y] for x in m)
    assert all(m.shape == (16, 6) for m in relations)
    assert (kron(y.T, line.T)*relations[1]).is_zero_matrix
    assert (kron(line.T, y.T)*relations[0]).is_zero_matrix and y[0] == 1
    return relations, line


def width_four(relations, vertex):
    """Unsigned insertion matrix from three copies of 96 to 256.

    Negating the middle component of a kernel vector gives a cocycle on
    the three bar summands (2,1,1), (1,2,1), (1,1,2).
    """
    return sp.Matrix.hstack(
        kron(relations[vertex], eye(16)),
        kron(eye(4), relations[(vertex+1) % 4], eye(4)),
        kron(eye(16), relations[(vertex+2) % 4]))


def character_kernel(matrix, character):
    """Kernel on the prescribed Klein character, padded by zeros."""
    rows = [64*i+16*j+4*k+l for i, j, k, l in product(range(4), repeat=4)
            if i ^ j ^ k ^ l == character]
    columns = [i for i in range(matrix.cols) if not matrix[rows, i].is_zero_matrix]
    submatrix = matrix[rows, columns]
    assert sum(bool(x) for x in matrix[:, columns]) == sum(bool(x) for x in submatrix)
    basis = kernel(submatrix)
    result = sp.zeros(matrix.cols, basis.cols)
    for i, c in enumerate(columns):
        result[c, :] = basis[i, :]
    return result


def main():
    started = perf_counter()
    relations, line = input_matrices()
    v = eye(4)

    # Adjacent products vanish on A in L,V and on B in L,V,L, starting
    # at vertex 2.  The diagonal width-four cycles are B tensor y.
    a = kron(line, v)*kernel(relations[2].T*kron(line, v))
    b = kron(line, v, line)*kernel(sp.Matrix.vstack(
        kron(relations[2].T*kron(line, v), eye(2)),
        kron(eye(2), relations[3].T*kron(v, line))))
    assert a.shape == (16, 4) and b.shape == (64, 4)
    words = [[1, j, k, 0] for j, k in product((2, 3), range(2))]
    assert b[[16*i+4*j+k for i, j, k, _ in words], :].to_DM().rank() == 4

    # For E_3^* intersect the two relation insertions.  A sign on either
    # projection is immaterial for testing zero products separately.
    def projections(i):
        pair = kernel(sp.Matrix.hstack(kron(relations[i], v),
                                       kron(v, relations[(i+1) % 4]))).T
        assert pair.shape == (4, 48)
        return pair


    # All three initial letters must multiply to zero in adjacent pairs.
    # The terminal triple has shape V,L,y, with L*y already zero.
    mid = kron(v, relations[3].T)*kron(a, v)
    left = kron(a, v)*kernel(mid)
    right = kron(v, line)*kernel(relations[3].T*kron(v, line))
    assert left.shape == (64, 8) and right.shape == (16, 4)
    p = projections(0)[:, 24:]  # V_0 times E_{1,2}
    q = projections(1)[:, :24]  # E_{1,2} times V_3
    # The E_2 slot crosses the internal cut at width four.
    constraints = sp.Matrix.vstack(
        kron(kron(eye(16), p)*kron(left, eye(6)), eye(4)),
        kron(eye(8), kron(q, v)*kron(eye(6), right)))
    assert constraints.shape == (384, 192)
    rank = rational_rank(constraints)
    assert rank == 88

    # Evaluate [i,alpha,j,k,0].  Only the final component (1,1,2)
    # of alpha is used.  Adjoining the eight rows to the constraints
    # computes the rank of the pairing on the common nullspace.
    insertion = width_four(relations, 3)
    cocycles = character_kernel(insertion, 0)
    assert (insertion*cocycles).is_zero_matrix
    indices = list(product(range(2), repeat=3))
    factors = [kron(left[16*i:16*(i+1), :], eye(6), right[[4*j+k], :])
               for i, j, k in indices]
    for column in range(cocycles.cols):
        end = cocycles[192:, column].T
        pairing = sp.Matrix.vstack(*(end*f for f in factors))
        if pairing.is_zero_matrix:
            continue
        combined = rational_rank(sp.Matrix.vstack(constraints, pairing))
        if combined == rank+8:
            break
    else:
        raise AssertionError("No full-rank pairing")
    print(json.dumps({
        "status": "PASS", "parameter": "36107/31164", "corner_vertex": 2,
        "diagonal_words": words, "constraint_shape": constraints.shape,
        "constraint_rank": rank, "cycle_dimension": constraints.cols-rank,
        "character": 0, "cocycle_column": column,
        "defect_one_indices": indices, "combined_rank": combined,
        "seconds": round(perf_counter()-started, 3)
    }, indent=2))


if __name__ == "__main__":
    main()
