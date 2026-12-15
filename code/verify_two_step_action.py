"""ts-eval. Check identities over Q(a,b), before specializing the elliptic curve."""

from itertools import product
import sympy as sp


def check():
    a, b = sp.symbols("a b")
    alpha = {1: a, 2: b, 3: -(a + b) / (1 + a*b)}
    triples = [(1, 2, 3), (2, 3, 1), (3, 1, 2)]
    weight = {1: 1, 2: (1-a)/(1+b), 3: (1+a)/(1-alpha[3])}
    right = {1: 1, 2: (1+alpha[3])/(1-alpha[3]), 3: (1-b)/(1+b)}
    q = sp.symbols("q0:4")
    indices = range(4)

    def zero(z):
        assert sp.cancel(z) == 0, z

    def check_relation(pair):
        for i in indices:
            zero(pair[i, i])
        for i, j, k in triples:
            u, v, s, t = (pair[0, i], pair[i, 0], pair[j, k], pair[k, j])
            zero(s + t + alpha[i]*(u - v))
            zero(s - t + u + v)

    top = dict.fromkeys(product(indices, repeat=4), 0)

    def orbit(word, coefficient):
        for _ in indices:
            if top[word]:
                zero(top[word] - coefficient)
            top[word] = coefficient
            word = word[1:] + word[:1]
            coefficient = -coefficient

    spatial = sp.zeros(3)
    affine = sp.zeros(3, 4)
    for i, j, k in triples:
        t = alpha[i]
        zero((1+t)*weight[i] - (1-alpha[k])*weight[k])
        zero((1-t)*right[k] - (1+t)*right[j])
        orbit((0, i, 0, i), weight[i])
        orbit((0, i, j, k), -(1+t)*weight[i]/2)
        orbit((0, i, k, j), (1-t)*weight[i]/2)
        orbit((j, k, j, k), t*weight[i])
        r, s = sp.zeros(4), sp.zeros(4)
        r[i, 0], r[j, k], r[k, j] = -2, 1-t, -1-t
        s[0, i], s[j, k], s[k, j] = 2, -1-t, 1-t
        for relation in (r, s):
            check_relation(relation)
        spatial[i-1, :] = (sp.Matrix([q])*r)[:, 1:]
        affine[i-1, :] = sp.Matrix([q])*s

    left_null = sp.Matrix([[weight[i]*q[i] for i in range(1, 4)]])
    right_null = sp.Matrix([right[i]*q[i] for i in range(1, 4)])
    for entry in list(left_null*spatial) + list(spatial*right_null):
        zero(entry)
    for i, j, k in triples:
        minor = spatial.minor_submatrix(i-1, i-1).det()
        zero(minor - (1+alpha[j])*(1-alpha[k])*q[i]**2)
        value = (affine[i-1, 1:]*right_null)[0]
        zero(value - 2*right[i]*q[0]*q[i] - ((1-alpha[i])*right[j] - (1+alpha[i])*right[k])*q[j]*q[k])

    for side in range(4):
        for h, l in product(indices, repeat=2):
            def entry(i, j):
                word = (i, j, h, l)
                return top[word[-side:] + word[:-side]]
            check_relation(sp.Matrix(4, 4, entry))

    for t in indices:
        value = sum(q[i]*q[j]*top[t, i, 0, j] for i, j in product(indices, repeat=2))
        target = sum(weight[i]*q[i]**2 for i in range(1, 4)) if t == 0 else 0
        zero(value - target)
    print("Q(a,b): six relations, 64 adjacent slices, two spatial kernels, "
          "three minors, four contractions verified")


if __name__ == "__main__":
    check()
