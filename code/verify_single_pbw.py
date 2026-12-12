"""Exact single-factor PBW matrices. Python >=3.9, SymPy, assertions on."""
from itertools import combinations
import sympy as sp

from verify_isolated_extension import D, E, F, RX, RY, check, l as root, reduce, unit

M = sp.Matrix
K = sp.kronecker_product
I = sp.eye(2)
L, q = sp.symbols("L q")


def basis(H, a):
    return M.hstack(*(M([t - H[1, 1], H[1, 0]]) for t in (1, a))).applyfunc(reduce)


def inv(A):
    unit(A.det())
    return A.inv().applyfunc(reduce)


def mul(A, B):
    return (A * B).applyfunc(reduce)


def red(x):
    return sp.rem(x.expand(), L**2 - L + 1, L).expand()


def clean(T):
    return T.applyfunc(red)


A, B = basis(D, root**2), basis(E, (1-root)**2)
G = mul(mul(K(inv(B), inv(A)), F), K(A, B))
unit(G[0, 2])
unit(G[0, 1])
A = mul(A, sp.diag(1, reduce(1/G[0, 2])))
B = mul(B, sp.diag(1, reduce(1/G[0, 1])))
u, v = M([0, 1, 1-L, 0]), M([0, 1, L, 0])
for C, r, w in [(A, RX, u), (B, RY, v)]:
    J = inv(C)
    h = mul(mul(J, r), J.T).reshape(4, 1)
    unit(h[1])
    check(h-h[1]*w.subs(L, root))
T = M([[3*L-6, 9, 9, 18-9*L],
       [3, 6-3*L, -3*L-3, 9-9*L],
       [3, -3*L-3, 6-3*L, 9-9*L],
       [2*L-4, 3-3*L, 3-3*L, 3*L+3]])/9
check(mul(mul(K(inv(B), inv(A)), F), K(A, B))-T.subs(L, root))
H = sp.diag(1, -L)
assert clean(K(T, I)*K(I, T)*K(u, I)-K(I, u)*H) == sp.zeros(8, 2)
assert clean(K(I, T)*K(T, I)*K(I, v)-K(v, I)*H) == sp.zeros(8, 2)
print("Single factor in the eigenbases verified.")

f, g = M(2, 4, sp.symbols("f:8")), M(1, 4, sp.symbols("g:4"))


def mat(y, h):
    return clean(y.reshape(y.rows*y.cols, 1).jacobian(list(h)))


X = mat((T*K(f, I)+K(I, f)*K(T, I))*K(I, v), f)
Y = mat((T*K(I, f)+K(f, I)*K(I, T))*K(u, I), f)
assert red(X.det(method="domain-ge")) == -27
assert red(Y.det(method="domain-ge")) == 27*L
print("Mixed linear determinants -27, 27 L.")
Aq = mat((K(I, g)+q*K(g, I)*K(I, T))*K(u, I), g)
Bq = mat((K(g, I)+q*K(I, g)*K(T, I))*K(I, v), g)
P = M([[0, 0, 0, L-1], [0, L, 0, 0], [0, 0, L, 0], [1, 0, 0, 0]])
assert clean(Bq-P*Aq) == sp.zeros(4, 4)
assert not red(Aq.det()-(q-L)**2*(q+1)*(q-1+L))


def rank(C):
    for k in range(4, 0, -1):
        for rows in combinations(range(4), k):
            for cols in combinations(range(C.cols), k):
                if red(C.extract(rows, cols).det(method="domain-ge")) != 0:
                    return k
    return 0


assert [rank(clean(Aq.subs(q, b))) for b in (-1, L, 1-L)] == [3, 2, 3]
for j, t in enumerate((1, L)):
    w = I[:, j]
    U = clean(K(w, I)-t*t*K(H, w))
    V = clean(K(I, w)-t*t*K(w, H))
    assert clean(U-v*U[1, :]) == sp.zeros(4, 2)
    assert clean(V-u*V[1, :]) == sp.zeros(4, 2)
    c, d = ((w*h[1, :]).reshape(4, 1) for h in (U, V))
    assert not any(clean(d-P*c))
    assert c == [M([0, 1, 0, 0]), M([0, 0, 1-L, 0])][j]
    for b in (t, -t):
        R = clean(Aq.subs(q, b))
        assert rank(R) == rank(R.row_join(c))
print("Constant ranks 3,2,3 and simultaneous PBW lifting verified.")

# Moving coefficients in D: the mixed right sides must admit eigenvector lifts.
for j in (0, 1):
    for i in (0, 1):
        lj = clean(K(I[:, j], I)-L**(2*j)*K(H, I[:, j]))[1, :]
        ri = clean(K(I, I[:, i])-L**(2*i)*K(I[:, i], H))[1, :]
        cij = (I[:, i]*lj).reshape(4, 1)
        dij = (I[:, j]*ri).reshape(4, 1)
        assert not any(clean((-L)**i*P*cij - (-L)**j*dij))
        for sign in (1, -1):
            rho, sigma = sign*(-L)**j, sign*(-L)**i
            delta = red(rho*sigma**4)
            assert not red(delta**6 - 1)
            O = clean(delta*Aq.subs(q, delta**5))
            assert rank(O) == rank(O.row_join(cij)) == (4 if sign == 1 else 3 - i*j)
print("Shifted mixed identities and eight augmented ranks verified.")
