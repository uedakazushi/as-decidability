"""Check the sharp example for og-linear by normalized bar chains over Q."""

from collections import defaultdict


def words(n):
    if n == 0:
        yield ()
    for a in (1, 2):
        if a <= n:
            for w in words(n - a):
                yield (a,) + w


def rank(columns):
    """Only x times x survives. Unit pivots make the elimination exact."""
    pivots = {}
    for w in columns:
        u = {w[:i] + (2,) + w[i + 2:]: (-1)**i
             for i in range(len(w) - 1) if w[i] == w[i + 1] == 1}
        while u:
            key = max(u)
            if key not in pivots:
                assert abs(u[key]) == 1
                pivots[key] = u
                break
            factor = u[key] * pivots[key][key]
            for t, c in pivots[key].items():
                u[t] = u.get(t, 0) - factor * c
                if not u[t]:
                    del u[t]
    return len(pivots)


def check():
    largest = 0
    for n in range(16):
        chains = defaultdict(list)
        for w in words(n):
            chains[len(w)].append(w)
        ranks = [rank(chains[i]) for i in range(n + 2)]
        betti = [len(chains[i]) - ranks[i] - ranks[i + 1] for i in range(n + 1)]
        j, r = divmod(n, 3)
        assert betti == [int(r != 2 and i == 2 * j + r) for i in range(n + 1)]
        for i, multiplicity in enumerate(betti):
            if multiplicity:
                largest = max(largest, n - i)
        assert largest == n // 3
    print("PASS og-linear: k[x]/(x^3), widths 0..15, maximal defect floor(N/3)")


if __name__ == "__main__":
    check()
