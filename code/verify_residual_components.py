"""Independent small checks for the labels in the residual component theorem."""
from itertools import combinations_with_replacement, product
from math import comb

# Exponents for diag(1,-i,-1) in powers of -i.
words = {w for w in product(range(3), repeat=3) if sum(w) % 4 == 0}
assert words == {(0, 0, 0), (0, 2, 2), (2, 0, 2), (2, 2, 0),
                 (1, 1, 2), (1, 2, 1), (2, 1, 1)}
for r in range(4):
    # The rotation sends (x,y,z) to (y,z,x). Compare coefficients mod 4.
    for x, y, z in words:
        assert r*(y+2*z - (z+2*x) - x) % 4 == 0
    for k in range(4):
        assert all(k*sum(w) % 4 == 0 for w in words)
        assert (-(r+k)*sum(range(3)) - (r+k)) % 4 == 0

for s in range(1, 7):
    # Use 0/1 for +/- signs and the flattened index 2a+b for each pair.
    orbits = {min(p, tuple(3-x for x in p[::-1]))
              for p in combinations_with_replacement(range(4), s)}
    b = len(orbits)
    assert 2*b == comb(s+3, 3) + (s//2+1 if s % 2 == 0 else 0)
    # Encode the absolute label pair by 4a+b.
    c = sum(any(x//4 % 2 or x % 2 for x in p)
            for p in combinations_with_replacement(range(16), s))
    assert c == comb(s+15, 15) - comb(s+3, 3)
    print("s, b_s, c_s:", s, b, c)
