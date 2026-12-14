#!/usr/bin/env python3
"""Test the two cokernel formulas on the non-Koszul four-window t_* over QQ.

The two totals use independently computed ranks of the right complex of A.
Only the indicated finite degrees are tested.
"""
from math import comb

import verify_klein_boundary as boundary
from verify_klein_early_obstruction import PARAMETER


def main():
    _, relations = boundary.input_at(PARAMETER)
    basis, image = boundary.point.paths(relations, 6)
    dual, dual_image = boundary.point.paths(boundary.point.quadratic_dual(relations), 5)
    assert boundary.dimensions(dual, 5) == [[1, 4, 6, 4, 1, 0]] * 4
    records = boundary.koszul_components(basis, image, dual, dual_image, 6, 4)
    cokernels = {}
    for record in records:
        n = record["internal_degree"]
        for u in range(4):
            # P_u is the term u+1. The incoming map is d_{u+2}.
            cokernels[u, n] = sum(
                row["dimensions"][u+1] - (row["ranks"] + [0])[u+1]
                for row in record["components"]
            )
    # L_3 = P_3. Width seven only needs A_3.
    cokernels[3, 7] = sum(row[3] for row in boundary.dimensions(basis, 6))
    widths, shifted = [], []
    expected, previous = [], 4
    for n in range(1, 5):
        widths.append(cokernels[0, n] + 2 * sum(cokernels[u, n] for u in range(1, 4)))
        shifted.append(sum(cokernels[u, n+u] for u in range(4)))
        expected.append(4 * sum(comb(4, i) * comb(n-i+3, 3)
                                for i in range(1, n+1)))
        previous = 64 * comb(n+2, 3) - previous
        assert shifted[-1] - previous == (4 if n == 4 else 0)
    assert [a-b for a, b in zip(widths, expected)] == [0, 0, 0, 4]
    print("PASS QQ: L[1..4]", widths, "D[1..4]", shifted, "excess 4 in degree 4")


if __name__ == "__main__":
    main()
