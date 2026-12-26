"""One-sided check for a rational square-cell challenger. See Sections 8-11."""

import json
import sys
from fractions import Fraction
from flint import arb as R, ctx


def need(b):
    if not b:
        raise ValueError("invalid or inconclusive record")


def decode(data):
    need(type(data) is list and len(data) == 3)
    m, precision, pairs = data
    need(type(m) is type(precision) is int and m >= 1 and precision >= 64)
    need(type(pairs) is list and len(pairs) > 0)
    shifts = []
    for v in pairs:
        need(type(v) is list and len(v) == 3)
        a, b, d = v
        need(all(type(j) is int for j in v) and d > 0)
        shifts.append((Fraction(a % d, d), Fraction(b % d, d)))
    return m, precision, shifts


def logmean(y, negative, n):
    r = (-2 * R.pi() * y).exp()
    q = -r if negative else r
    b = -R.pi() * y / 6
    for j in range(1, n + 1):
        b += 2 * (1 - q**j).log()
    err = 2 * r ** (n + 1) / ((1 - r) * (1 - r ** (n + 1)))
    return b + R(0, err.upper())


def benchmark(n):
    y = R(3).sqrt() / 2
    return (-logmean(y, True, n)).exp() / (2 * y).sqrt()


def line(n, m, a):
    weights = [2 * (-R.pi() * j**2 / 2).exp() for j in range(1, m + 1)]
    for i in range(n):
        x = Fraction(i, n) - a
        h = 2 * R(x.numerator) / x.denominator
        even, odd = R(1), R(0)
        for j, b in enumerate(weights, 1):
            term = b * (j * h).cos_pi()
            if j % 2:
                odd += term
            else:
                even += term
        yield even + odd, odd


def cell(data):
    m, ctx.prec, shifts = decode(data)
    k = len(shifts)
    n = k * m + 1
    root = R(2).sqrt()
    b = logmean(R(1), False, m * m + 4)
    g = (-R.pi() / 2).exp()
    tail = 2 * g ** ((m + 1) ** 2) / (1 - g ** (2 * m + 3))
    err = 2 * tail * (1 + 2 * g / (1 - g)) / root
    sup = (1 + 2 * g / (1 - g)) ** 2 / root
    grid = [R(1)] * (n * n)
    for x, y in shifts:
        u = list(line(n, m, x))
        v = list(line(n, m, y))
        for i, (p, q) in enumerate(u):
            for j, (s, t) in enumerate(v):
                grid[i * n + j] = grid[i * n + j] * (p * s - 2 * q * t) / root
    error = k * err * sup ** (k - 1)
    return (sum(grid) / n**2 + R(0, error.upper())) * (-k * b).exp()


def verify(data):
    t = cell(data)
    ref = benchmark(data[0] ** 2 + 4)
    need(t.is_finite() and t > 0 and t < ref)
    return t, ref


if __name__ == "__main__":
    try:
        need(len(sys.argv) == 2)
        with open(sys.argv[1], encoding="utf8") as f:
            print("Strict improvement verified", *verify(json.load(f)))
    except (OSError, ValueError, TypeError, OverflowError, ZeroDivisionError) as e:
        raise SystemExit(f"Rejected. {e}")
