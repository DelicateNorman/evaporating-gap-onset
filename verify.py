"""Bracket the entrance amplitude of the nonlinear two-gap equation."""

from fractions import Fraction
from functools import lru_cache
import sys
from flint import arb, ctx

ctx.prec = 320
one = arb(1)
degree = 60


@lru_cache(None)
def linear():
    root = (2 / arb.pi()).sqrt()
    c = [
        2 * root * (one * 8) ** (-3 * one / 4) * (3 * one / 4).gamma(),
        root * (one * 8) ** (-one / 4) * (one / 4).gamma(),
    ]
    # psi'' +16s psi'-8 psi=0.
    for k in range(380):
        c.append(c[k] * (8 - 16 * k) / ((k + 1) * (k + 2)))
    W = sum(v * (-2) ** k for k, v in enumerate(c[:-2]))
    H = sum(k * v * (-2) ** (k - 1) for k, v in enumerate(c[:-2]) if k)
    for k in (380, 381):
        W += arb(0, 2 * abs(c[k]) * 2**k)
        H += arb(0, k * abs(c[k]) * 2**k)
    if not 0 < W < H < one / 10**13:
        raise ValueError("linear")
    return H, W


def step(s, h, w, M, dt):
    # Complex-time disk: radius R=1/(100+128 M^2). Step is at most R/4.
    if not (abs(h) < M and abs(w) < M and 4 * dt * (100 + 128 * M * M) <= 1):
        raise ValueError("domain")
    a, b, sq = [h], [w], []
    for n in range(degree):
        sq.append(sum(a[j] * a[n - j] for j in range(n + 1)))
        cube = sum(sq[j] * a[n - j] for j in range(n + 1))
        a.append(
            (-16 * (s * a[n] + (a[n - 1] if n else 0)) + 8 * b[n] + 16 * cube) / (n + 1)
        )
        b.append(a[n] / (n + 1))
    tail = arb(0, M * one / 4**degree)

    def value(v):
        y = v[-1]
        for x in reversed(v[:-1]):
            y = x + dt * y
        return y + tail

    return value(a), value(b)


@lru_cache(None, typed=True)
def classify(k):
    if type(k) is not int or not 10**10 < k < 5 * 10**10:
        raise ValueError("range")
    A = arb(k) / 10**11 + arb(0, one / 10**26)
    h, w = [A * x for x in linear()]
    t = Fraction(-2)
    for j in range(6000):
        s = arb(t.numerator) / t.denominator
        if not (h > 0 and w > 0):
            raise ValueError("resolution")
        if not t:
            return "finite", j, s, h, w
        if s + 1 / (32 * h * h) < 0:
            return "early", j, s, h, w
        M = 1
        while abs(h) >= M or abs(w) >= M:
            M *= 2
            if M > 2**30:
                raise ValueError("scale")
        step_limit = 4 * (100 + 128 * M * M)
        u = min(-t, Fraction(1, 2 ** step_limit.bit_length()))
        h, w = step(s, h, w, M, arb(u.numerator) / u.denominator)
        t += u
    raise ValueError("step budget")


def verify(a, b):
    if type(a) is not int or type(b) is not int or not 0 < b - a <= 2:
        raise ValueError("interval")
    for k, target in [(a, "finite"), (b, "early")]:
        kind, j, s, h, w = classify(k)
        print(k, kind, j, s.str(9), h.str(12), w.str(12))
        if target != kind:
            raise ValueError("wrong endpoint")


if __name__ == "__main__":
    verify(
        *(map(int, sys.argv[1:]) if len(sys.argv) > 1 else [27412280436, 27412280438])
    )
