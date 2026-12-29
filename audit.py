"""Independent double-precision test; no interval claims here."""

import numpy as np
from math import gamma
from scipy.integrate import solve_ivp, quad
from scipy.optimize import brentq


def ivp(rhs, t, y):
    z = solve_ivp(rhs, t, y, method="DOP853", rtol=5e-14, atol=2e-16)
    if not z.success:
        raise ArithmeticError(z.message)
    return z.y[:, -1]


def crossing(A):
    # Integrate the entrance formulas with t = x^2; remove the Gaussian factor.
    def quad0(n):
        return quad(
            lambda x: x**n * np.exp(-8 * x**4 - 32 * x * x),
            0,
            np.inf,
            epsabs=1e-14,
            epsrel=1e-14,
        )[0]

    start = 4 * A * np.sqrt(2 / np.pi) * np.array([quad0(0), 2 * quad0(2)])

    def forward(s, Y):
        a, b = Y
        return [8 * b + 16 * np.exp(-16 * s * s) * a**3, a + 16 * s * b]

    s = -0.1
    H, W = ivp(forward, [-2, s], start) * np.exp(-8 * s * s)

    def backward(r, Y):
        t, w = Y
        u = -1 / (16 - 16 * t * r * r + 8 * w * r**3)
        return [r * u, u]

    return ivp(backward, [1 / H, 0], [s, W])[0]


print("reciprocal shooting", brentq(crossing, 0.27, 0.28, xtol=2e-15))
for k in (27412280436, 27412280438):
    print("continued crossing time", k, crossing(k / 10**11))


def transfer(m, z):
    # Factor out integrated growth by solving in lost volume.
    E = m**-4
    a = np.cos(z / (2 * m * m)) ** -2

    def rhs(t, Y):
        u = 1 - t
        h, k = Y
        return [k / (E * u**3), h - (2 * u - a) * k / (E * u**3)]

    out = solve_ivp(rhs, [0, 0.5], [1, 0], rtol=1e-9, atol=1e-16, method="Radau")
    if not out.success:
        raise ArithmeticError(out.message)
    return out.y[0, -1] / m * np.exp(-1.5 * (a - 1) / E)


for m in (8, 16, 32, 64):
    ratios = []
    for z in (0, 1, 2):
        v0 = np.sqrt(2 / np.pi) * gamma(0.25) / 8**0.25
        ratios.append(transfer(m, z) / (v0 * np.exp(-3 * z * z / 8)))
    print("linear transfer / limit", m, *ratios)
