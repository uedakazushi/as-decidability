"""Width-two tangent equations at the determinant, over F_P (d = 3, 4, 5).

Run with python3 -B code/verify_cyclic_slice.py. Both kernels retain scale.
These finite rank checks say nothing about higher-order obstructions.
"""
from itertools import chain, combinations, combinations_with_replacement, product
from math import comb

from verify_quantum_components import P, rank, tangent_rows, trace


def cyclic_rows(d):
    sign = (-1)**(d - 1)
    for word in product(range(d), repeat=d):
        rotated = word[1:] + word[:1]
        if rotated != word:
            yield {word: 1, rotated: -sign}
        elif sign == -1:
            yield {word: 2}


def commutator_rows(q, include_tensor):
    # Tensor columns have length d, Euler columns (j,b) encode [x_b]Z_j.
    # The complement column at the determinant is sign * (ij - ji).
    letters = range(len(q))
    for i, j in combinations(letters, 2):
        tail = tuple(a for a in letters if a not in (i, j))
        sign = trace(q, (i, j) + tail)
        for k, l in combinations_with_replacement(letters, 2):
            # Coefficient of x_k x_l in f_ij - (x_i Z_j - x_j Z_i).
            row = {}
            for a, b in {(k, l), (l, k)}:
                if include_tensor:
                    row[(a, b) + tail] = sign
                if a == i:
                    row[j, b] = -1
                if a == j:
                    row[i, b] = 1
            yield row


def check(d):
    q = [[1] * d for _ in range(d)]
    orbit = d**3 - d**2 - d + 2
    euler = rank(commutator_rows(q, False))
    assert euler == d**2 - 1
    target = comb(d, 2) * comb(d + 1, 2) - euler
    for cyclic in (False, True):
        def equations():
            yield from tangent_rows(q)
            if cyclic:
                yield from cyclic_rows(d)

        base = rank(equations())
        kernel = d**d - base
        # Rank of [T 0; f -E] minus ranks of T and E gives
        # the rank of ker(T) -> quadratic bivectors / im(E).
        projected = rank(chain(equations(), commutator_rows(q, True))) - base - euler
        assert kernel == target + (1 if cyclic else orbit), (d, cyclic, kernel)
        assert projected == target, (d, cyclic, projected)
        print(f"d={d} cyclic={cyclic} kernel={kernel} projected={projected}")


if __name__ == "__main__":
    print(f"p={P}")
    for d in (3, 4, 5):
        check(d)
