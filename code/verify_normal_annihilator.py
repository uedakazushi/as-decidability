"""Exact checks for na-faces and na-pair.

Each block is a product of letters a_j except for one marked position
x_j = a_j e + b_j u.  Outside a merged pair we keep the block cuts and
the still marked positions, in order.  Inside it we retain the position
of the b-letter in the ordered a-word.  No words commute.
"""

from collections import Counter


def sparse(chain):
    # Unary plus on a Counter would also remove the negative coefficients.
    return Counter({row: a for row, a in chain.items() if a})


def face(chain, i):
    result = Counter()
    for row, a in chain.items():
        result[row[:i] + row[i + 1:]] += a
    return sparse(result)


def next_chain(old):
    # Double all old positions so that each gap has a free odd position.
    target = Counter({tuple(2 * k for k in w): a for w, a in old.items()})
    s = len(next(iter(target))) + 1
    chain = Counter()
    for i in reversed(range(s)):
        diff = target.copy()
        diff.subtract(face(chain, i))
        for w, a in diff.items():
            if a:
                z = 1 if i == 0 else w[i - 1] + 1
                assert z % 2 and (i == len(w) or z < w[i])
                chain[w[:i] + (z,) + w[i:]] += a
    chain = sparse(chain)
    assert sum(chain.values()) == 1
    assert all(1 <= w[0] <= w[-1] < 2**s and tuple(sorted(set(w))) == w
               for w in chain)
    assert all(face(chain, i) == target for i in range(s))
    return chain


def check_mergers(chain, n, length):
    for i in range(n - 1):
        terms = Counter()
        for row, a in chain.items():
            marks = tuple((k + 1) // 2 for k in row[::2])
            cuts = (0,) + tuple(k // 2 for k in row[1::2]) + (length,)
            assert len(marks) == n
            assert all(cuts[k] < m <= cuts[k + 1] for k, m in enumerate(marks))
            blocks = tuple((cuts[k] + 1, marks[k], cuts[k + 1]) for k in range(n))
            for k, sign in [(i + 1, 1), (i, -1)]:
                # e*u = -u*e.  The merged interval contains exactly one b.
                merged = (cuts[i] + 1, marks[k], cuts[i + 2])
                terms[blocks[:i], merged, blocks[i + 2:]] += sign * a
        assert not sparse(terms)


def main():
    chain = Counter({(): 1})
    for s in range(1, 7):
        chain = next_chain(chain)
        if s % 2:
            check_mergers(chain, (s + 1) // 2, 2**(s - 1))
        print(f"s={s}, terms={len(chain)}, coefficient sum={sum(chain.values())}")
    print("PASS: deletion through s=6, ordered mergers through N=3")


if __name__ == "__main__":
    main()
