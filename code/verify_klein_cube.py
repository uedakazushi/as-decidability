#!/usr/bin/env python3
"""A degree-four torsion element with nonnilpotent reduction at t_*."""
from itertools import product
import sympy as sp
from verify_klein_first_order import symbolic_tensor
from verify_klein_free_corner import input_data

def main():
    t, W, derivative = symbolic_tensor()
    value, _, roots, _, _, y, line = list(input_data())[-1]
    assert value == sp.Rational(36107, 31164)
    field = sp.QQ.algebraic_field(*(sp.sqrt(x) for x in roots))
    def exact(x):
        return x.to_DM().convert_to(field)
    I, kp = sp.eye, sp.kronecker_product
    flip = [4*j+i for i, j in product(range(4), repeat=2)]
    relations = []
    for A, B in [(W, derivative), (W.T, derivative.T)]:
        A, B = A.subs(t, value), B.subs(t, value)
        pivots = A.rref()[1]
        assert len(pivots) == 6
        C, D = A[:, pivots], B[:, pivots]
        relations.extend([(C, D), (C[flip, :], D[flip, :])])

    # Width four, start 0. M(t) is the full matrix of relation insertions.
    M, D = [sp.Matrix.hstack(*[
        kp(I(4**i), relations[i][k], I(4**(2-i))) for i in range(3)])
        for k in range(2)]
    rows = [64*a+16*b+4*c+d for a,b,c,d in product(range(4),repeat=4)
            if a ^ b ^ c ^ d == 0]
    cols = [i for i in range(M.cols) if not M[rows,i].is_zero_matrix]
    K = M[:,cols].to_DM().nullspace().to_Matrix()
    assert K.shape == (18,72)
    z = K[5,:].T
    assert (M[:,cols]*z).is_zero_matrix
    H = (D[:,cols]*z).reshape(16,16)

    # Width four, start 2. Obtain a block functional annihilating
    # the inner relations and compatible with itself at every seam.
    L = line.T
    arrows = [L, I(4), L, y.T]
    images = [kp(arrows[i],arrows[(i+1)%4])*relations[(i+2)%4][0]
              for i in range(4)]
    assert all(exact(image).is_zero_matrix for image in images[2:])
    block = sp.Matrix.hstack(kp(images[0],I(2)), kp(I(2),images[1]))
    kernel = exact(block.T).nullspace(divide_last=True)
    assert kernel.shape == (4,16)
    row = kernel.extract([0],list(range(16)))
    assert (row*exact(block)).is_zero_matrix
    S = (row*exact(kp(*arrows))).to_Matrix().reshape(16,16)
    B = exact(S)*exact(H)
    trace = (B*B).to_Matrix().trace()
    cube = (B*B*B*exact(S)).to_Matrix()[0,0]
    assert trace != 0 and cube != 0
    print(f"trace = {trace}, cube = {cube}")

if __name__ == '__main__':
    main()
