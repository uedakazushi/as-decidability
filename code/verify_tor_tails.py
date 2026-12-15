#!/usr/bin/env python3
"""Numerical certificates for ds-tail and ds-ratios over the integers."""
from math import comb


def differences(d, generators):
    length = len(generators)
    f = [comb(length-i+d-2, d-2) for i in range(length+1)]
    return [g*f[j] - sum(f[i]*sum(generators[:i])
                         for i in range(j+1, length+1))
            for j, g in enumerate(generators)]


def main():
    assert differences(4, [1, 1]) == [1, 1]
    assert differences(6, [3, 4, 5]) == [13, 13, 13]
    for d in range(6, 500):
        assert min(differences(d, [3, 4, 5])) > 0
    count = 0
    for d in range(5, 102):
        for length in range(1, (d-2)//3+1):
            assert min(differences(d, [2**j for j in range(length)])) > 0
            count += 1
    print("PASS positive comparison vectors and dyadic estimates", count)
    found = 0
    for g in range(1, 42):
        for p in range(2*g+1):
            for q in range(g+1):
                diffs = differences(5, [g, p, q])
                assert diffs == [5*(g-p)-q, 5*(p-g)-q, 3*q-g-p]
                if max(diffs) <= 0:
                    assert 7*g <= 8*p and 7*p <= 8*g
                    found += 1
    # Endpoints only for this relaxation, without claiming realizability.
    assert max(differences(5, [8, 7, 5])) == 0
    assert max(differences(5, [7, 8, 5])) == 0
    print("PASS feasible integer triples and endpoints", found)


if __name__ == "__main__":
    main()
