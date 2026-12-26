"""Exact checks for circularly and linearly polarized input examples."""

from collections import defaultdict
from itertools import product
from math import factorial, prod
from fractions import Fraction as F

rays = [(1, 0), (0, 1), (1, 1), (1, -1), (1, 1j), (1, -1j)]


def xy(z):
    assert z == complex(int(z.real), int(z.imag))
    return int(z.real), int(z.imag)


def coeff_perm(rows):
    d = len(rows[0])
    p = {(0,) * d: (1, 0)}
    for row in rows:
        q = defaultdict(lambda: (0, 0))
        for j, z in enumerate(row):
            if z:
                a, b = xy(z)
                for m, (x, y) in p.items():
                    t = m[:j] + (m[j] + 1,) + m[j + 1:]
                    u, v = q[t]
                    q[t] = u + a * x - b * y, v + b * x + a * y
        p = q
    return sum((x * x + y * y) * prod(map(factorial, m)) for m, (x, y) in p.items())


def subset_perm(rows):
    # Ryser on the Gram matrix with exact Gaussian integer products
    h = [[xy(sum(a.conjugate() * b for a, b in zip(u, v))) for v in rows] for u in rows]
    val = imag = 0
    for bits in product([0, 1], repeat=len(rows)):
        idx = [i for i, bit in enumerate(bits) if bit]
        x, y = (-1) ** (len(rows) - len(idx)), 0
        for row in h:
            a = sum(row[j][0] for j in idx)
            b = sum(row[j][1] for j in idx)
            x, y = a * x - b * y, a * y + b * x
        val += x
        imag += y
    assert imag == 0
    return val


def check(rows):
    both = [[x * y.conjugate() for x in u for y in u] for u in rows]
    p, q = coeff_perm(rows), coeff_perm(both)
    if len(rows) <= 12:
        assert p == subset_perm(rows) and q == subset_perm(both)
    lengths = prod(int(sum((z.conjugate() * z).real for z in v)) for v in rows)
    return F(q, p * lengths)


if __name__ == "__main__":
    assert check([(1, 0)] * 6) == check([(1, 0), (0, 1)]) == 1
    for j in (1, 2, 3, 4):
        print("octahedron", 6 * j, check(rays * j))
