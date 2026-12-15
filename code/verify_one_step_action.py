"""oa-top over F_1009. Use the same eight ternary systems as mt-ci."""
from itertools import product
import numpy as np
from verify_matrix_transfer import P, D, I, M, eliminate, kernel, clifford


def rank(x):
    return len(eliminate(x)[1])


def check(seed):
    rng = np.random.default_rng(seed)
    ell = rng.integers(P, size=(D, D, D), dtype=np.int64)
    eye = np.eye(D, dtype=np.int64)
    skew = [np.outer(eye[i], eye[j]) - np.outer(eye[j], eye[i])
            for i in range(D) for j in range(i)]
    perp = np.array(skew + list(ell.transpose(0, 2, 1) @ ell)).reshape(6, 9) % P
    rel = kernel(perp)
    top = kernel(np.vstack([np.kron(eye, perp), np.kron(perp, eye)]))
    assert rel.shape == (3, 9) and top.shape == (1, 27)
    blocks = np.einsum('abi,abst->iast', ell, clifford()) % P

    for keep in [(0, 1), (0, 2), (1, 2)]:
        # Columns index (input letter, auxiliary coordinate), rows the output.
        first = blocks[:, keep, :, :].transpose(1, 3, 0, 2).reshape(2*M, 3*M)
        assert rank(first) == 2*M
        null = kernel(first)
        basis = np.vstack([null, np.eye(3*M, dtype=np.int64)[eliminate(first)[1]]])
        projection = eliminate(basis.T, True)[:M]
        assert np.array_equal(projection @ null.T % P, I)
        # f_2 on H x R and g_2 on the same domain, without projecting to W^B.
        partial = np.einsum('iabj,cbk->ijack', first.reshape(2, M, D, M),
                            rel.reshape(D, D, D)) % P
        # Input relation c, first letter b, second k, initial auxiliary j.
        sub = partial.transpose(0, 4, 2, 3, 1).reshape(2*D*M, D*M)
        assert rank(sub) == D*M
        f_two = np.kron(eye[:2, :2], first) @ sub % P
        g_two = np.kron(eye[:2, :2], projection) @ sub % P
        out = f_two.reshape(2, 2, M, D*M)
        assert not ((out + out.transpose(1, 0, 2, 3)) % P).any()
        assert rank(f_two) == M and rank(np.vstack([f_two, g_two])) == D*M
        # Apply L to the first two letters of the cubic, leaving the last
        # unprocessed. Its remaining pair must already lie in ker L.
        actions = first.reshape(2, M, D, M)
        half = np.zeros((2, 2, D, M, M), dtype=np.int64)
        for a, b, i, j, k in product(range(2), range(2), range(D), range(D), range(D)):
            half[a, b, k] += top.reshape(D, D, D)[i, j, k] * (
                actions[b, :, j, :] @ actions[a, :, i, :] % P)
        half %= P
        assert not ((half + half.transpose(1, 0, 2, 3, 4)) % P).any()
        last = half[0, 1].reshape(D*M, M)
        assert not (first @ last % P).any()
        assert rank(projection @ last % P) == M

        # Neighboring actions. For X fix one output covector, for Y one
        # input vector. Project two successive outputs to Sym^2(k^2).
        sym = np.array([[[1, 0], [0, 0]], [[0, 1], [1, 0]], [[0, 0], [0, 1]]])
        right = np.einsum('sab,aijk,cjl->sckbli', sym, actions,
                          rel.reshape(D, D, D)).reshape(9*M, 2*D*M)
        left = np.einsum('sab,bilk,cjl->sciajk', sym, actions,
                         rel.reshape(D, D, D)).reshape(9*M, 2*D*M)
        assert rank(right) == rank(left) == 2*D*M - M
        assert not (right @ actions.transpose(0, 2, 3, 1).reshape(2*D*M, M) % P).any()
        assert not (left @ actions.transpose(0, 2, 1, 3).reshape(2*D*M, M) % P).any()


if __name__ == "__main__":
    for seed in range(8):
        check(seed)
    print("OK: 24 rectangular comparisons, ranks L=32, partial=48, f2=16, (f2,g2)=48, g3=16, both neighbor ranks 80")
