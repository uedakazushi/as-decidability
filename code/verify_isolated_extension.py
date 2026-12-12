"""Exact checks for the central deformation of the isolated split example.

Run: python3 -B code/verify_isolated_extension.py (SymPy).
The model uses uedakazushi/nc-p3@5fb0b8a, sections/isolated_split_component.tex
and computations/verify_isolated_split_component.py, in the same order of bits.
No numerical specialization is used to prove a polynomial identity.
"""
from itertools import product

import sympy as s

e = s.Symbol("e")
i = s.I
modulus = (e**2 + 1)**3 - 4*e**3
K = s.kronecker_product
I = s.eye(2)
J = s.diag(1, -1)
S = s.eye(4)
S.row_swap(1, 2)


def reduce(x):
    num, den = s.cancel(x).as_numer_denom()
    # invert() fails if the denominator is not a unit in the quotient.
    inv = s.invert(den, modulus, e, domain=s.QQ_I) if den.has(e) else 1/den
    return s.rem(num*inv, modulus, e, domain=s.QQ_I).expand()


def check(m):
    assert m.applyfunc(reduce) == s.zeros(*m.shape)


def unit(x):
    assert reduce(x*reduce(1/x)) == 1


b = (e**5-e**4+3*e**3-7*e**2+6*e-2)/2
c = (e**3+e**2+3*e-1)/2
l = (e**5-e**4+2*e**3-8*e**2+5*e+1)/4
assert reduce(l**2-l+1) == 0
P = s.Matrix([[1, 1, 0, 0], [0, 0, 1, 1], [0, 0, 1, -1], [1, -1, 0, 0]])
T = P*s.diag(1, b, c, e)*P.inv()
Ti = P*s.diag(1, reduce(1/b), reduce(1/c), reduce(1/e))*P.inv()
X = s.Matrix([[1, 1], [i, -i]])
Y = X.T
RX = s.Matrix([[1, -1], [i, i]])
RY = s.Matrix([[1, -i], [1, i]])
F = (-K(I, X)*S*Ti*K(I, Y.inv())).applyfunc(reduce)
G = (-K(I, Y)*T*S*K(I, X.inv())).applyfunc(reduce)
check(F*G-s.eye(4))

# The 1010 block is determined by the first Schur complement.
# Testing both columns at each edge also verifies the relative scale.
maps = [RY.T, X/2, RX, s.Matrix([[1, -1], [-i, -i]])/2]
W = {}
for a, h, j, k in product(range(2), repeat=4):
    W[a, h+2, j, k+2] = T[2*a+h, 2*j+k]
    W[a+2, h, j+2, k] = Ti[2*h+a, 2*k+j]
    W[a+2, h, j, k+2] = W[a, h+2, j+2, k] = int(a == k and h == j)
    W[a, h, j+2, k+2] = maps[0][h, a]*maps[3][j, k]
    W[a+2, h+2, j, k] = maps[1][a, h]*maps[2][k, j]
frames = [(I, I), (X, Y), (J, l*J), (RX, l*RY)]


def block(p, pat):
    # Only the two row slots are transformed. The remaining slots
    # are the same in the pair of blocks used for a mixed relation.
    pat = tuple(map(int, pat))
    mat = s.zeros(4)
    for w, v in W.items():
        if tuple(t//2 for t in w) == pat:
            a, h, j, k = w[p:] + w[:p]
            mat[2*(a % 2)+h % 2, 2*(j % 2)+k % 2] = v
    return K(frames[p][pat[p]], frames[p+1][pat[p+1]])*mat


for p, (xy, yx) in enumerate([("0101", "1001"), ("0011", "0101"), ("0101", "0110")]):
    for pat in ("0011", "1100", "0110", "1001"):
        if pat[p] == pat[p+1]:
            C = block(p, pat)
            r = RX if pat[p] == "0" else RY
            check(C-r.reshape(4, 1)*C[0, :])
            unit(next(v for v in C if reduce(v) != 0))
    C = block(p, xy)
    unit(C.det(method="domain-ge"))
    check(block(p, yx)+F*C)
    xy2, yx2 = [("0110","1010"),("1010","1100"),("1001","1010")][p]
    check(block(p, yx2)+F*block(p, xy2))
print("Three adjacent relation spaces have the same ordinary presentation.")

# A factor line mapping across all of the other factor would give a
# nonzero decomposable vector in the kernel of this rearrangement.
for M in (F, G):
    U = s.Matrix(4, 4, lambda a, h: M[2*(a//2)+h//2, 2*(h % 2)+a % 2])
    unit(U.det(method="domain-ge"))
print("Both rearrangements are invertible.")

D = l*s.Matrix([[1-i, 1-i], [-1-i, 1+i]])/2
u = RX.reshape(4, 1)
v = RY.reshape(4, 1)
check(K(G, I)*K(I, G)*K(v, I)-K(I, v)*D)
x = s.Matrix([1-(1-i)*(1-l), 1])
L = K(x, I)-K(I, x)*D
check(L-u*L[0, :])
print("The Y-relation can be replaced by a central letter times x.")

# Both kinds of inhomogeneous corrections and the four possible multipliers.
E = (1-l)*s.Matrix([[1+i, 1-i], [-1-i, 1-i]])/2
check(K(F, I)*K(I, F)*K(u, I)-K(I, u)*E)
for H, rel, roots in ((D, u, (1, l**2)), (E, v, (1, (1-l)**2))):
    unit(H[1, 0])
    unit(roots[1]-1)
    for a in roots:
        w = s.Matrix([a-H[1, 1], H[1, 0]])
        check(H*w-a*w)
        L = a*K(w, I)-K(I, w)*H
        check(L-rel*L[0, :])
assert reduce(l*(1-l)) == 1
print("Both corrections work at q = 1, -1, l, -l.")
