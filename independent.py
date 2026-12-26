"""Uncertified diagnostics using holomorphic series and angular integration."""
import numpy as np
from controls import rect
from verify import cell


def grid_mean(shifts, n, harmonics):
    # Geometric mean of B_i is obtained by a separate 1D Gaussian series at y=0.
    t = np.arange(-harmonics, harmonics + 1)
    x = (np.arange(n) + 0.139) / n - 0.5
    y = (np.arange(n) + 0.283) / n - 0.5
    waves = np.exp(2j * np.pi * x[:, None] * t)
    log_b = 2 * np.log(abs(waves @ np.exp(-np.pi*t*t))).mean() - np.pi / 6
    f = np.ones((n, n))
    for a, b, d in shifts:
        yp = (y - b/d + .5) % 1 - .5
        g = np.exp(-np.pi * (yp[:, None] + t)**2 - 2j*np.pi*(a/d)*t)
        f *= abs(g @ waves.T)**2 * np.exp(-log_b)
    return f.mean()


def local(z, n):
    # Gauss integration on the Bloch sphere. Coordinates are the three Pauli components.
    r, w = np.polynomial.legendre.leggauss(n)
    v = np.exp(2j*np.pi*np.arange(2*n)/(2*n))
    p = np.sqrt(1-r[:, None]**2) * v
    l = z[0]*p.real + z[1]*p.imag + z[2]*r[:, None]
    return (w @ np.log(abs(1+l)**2/(1 + np.vdot(z,z).real)).mean(axis=1)) / 2


if __name__ == "__main__":
    for pts in ([[0, 0, 1], [2, -4, 7], [1, 5, 9]], rect(7, 4)):
        r = float(cell([5, 128, pts]).mid()) if len(pts) == 3 else 1.185541378794299
        for n, h in [(61, 4), (108, 6)]:
            ans = grid_mean(pts, n, h)
            assert abs(ans - r) < 1e-11
            print("theta sum", len(pts), n, f"{ans:.12f}")
    for vec in [[.6, .8, 0], [.6j, .8j, 0], [.6j, .8, 0]]:
        z = np.asarray(vec)
        v = -local(z * .0005, 30)/.0005**2
        expected = (4 * np.dot(z.real, z.real) + 2 * np.dot(z.imag, z.imag)) / 3
        assert abs(v - expected) < 1e-6
        print("quadratic term", f"{v:.6f}")
