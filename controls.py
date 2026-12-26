"""Rejection tests, one-zero references and multi-zero comparisons."""

from verify import R, ctx, benchmark, cell, verify


def rect(a, b):
    return [[(2 * i + j) * b, j * a, 2 * a * b] for j in range(2 * b) for i in range(a)]


def checks():
    ctx.prec = 160
    t = benchmark(30)
    print("triangle", t.str(26))
    print("optical benchmark", ((R(9) / 8) ** (R(3) / 2) / t).str(26))
    one = [[0, 0, 1]]
    two = [[0, 0, 1], [1, 1, 2]]
    samples = [one, two, rect(2, 1), rect(3, 2), rect(5, 3), rect(7, 4)]
    for j, shifts in enumerate(samples):
        val = cell([7, 160, shifts])
        assert val > t
        if not j:
            square = val
        if j == 1:
            assert val.overlaps(square)
        print("zeros", len(shifts), val.str(16))
    assert square.overlaps(cell([6, 96, [[-1, 2, 4]]]))
    bad = [None, 3, {}, True, [], [4, 90, []], [2, 90, [True]], [0, 96, one],
           [True, 96, two], [2.0, 96, one], [4, 63, one], [3, 72, [[0, 0, 0]]],
           [4, 128, [[0, 1, -3]]], [4, 96, [[False, 1, 2]]], [5, 96, [[0, 0]]],
           [2, 80, one * 2], [1, 96, two], [4, 96, one], [4, 96, rect(2, 1)]]
    for case in bad:
        try:
            verify(case)
        except ValueError:
            continue
        raise AssertionError(case)
    print("records rejected", len(bad))


if __name__ == "__main__":
    checks()
