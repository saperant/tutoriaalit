"""Jatkuvan säätimen diskretointi: kolme approksimaatiota derivaatalle."""

import cmath
import math
from typing import Literal

import numpy as np
from scipy import signal

# Luvun 8 johtokompensaattori C(s) = K (tau s + 1) / (alfa tau s + 1).
K, TAU, ALFA = 4.12, 0.0313, 0.284
W_C = 60.0


# @alku diskretoi
def diskretoi(h: float, tapa: str) -> tuple[list[float], list[float]]:
    """Differenssiyhtälön kertoimet: u[k] = -a1 u[k-1] + b0 e[k] + b1 e[k-1].

    C(s):ään sijoitetaan s:n paikalle approksimaatio:
      etenevä Euler   s = (z - 1) / h
      takeneva Euler  s = (z - 1) / (h z)
      Tustin          s = 2 (z - 1) / (h (z + 1))
    """
    p = ALFA * TAU
    if tapa == "etenevä Euler":
        return [K * TAU / p, K * (h - TAU) / p], [1.0, (h - p) / p]
    if tapa == "takeneva Euler":
        return ([K * (TAU + h) / (p + h), -K * TAU / (p + h)],
                [1.0, -p / (p + h)])
    n = 2 * p + h
    return ([K * (2 * TAU + h) / n, K * (h - 2 * TAU) / n],
            [1.0, (h - 2 * p) / n])
# @loppu diskretoi


def vaste(b: list[float], a: list[float], w: float, h: float) -> complex:
    z = cmath.exp(1j * w * h)
    return (b[0] * z + b[1]) / (a[0] * z + a[1])


jatkuva = K * (1j * W_C * TAU + 1.0) / (1j * W_C * ALFA * TAU + 1.0)
print(f"jatkuva säädin taajuudella {W_C:.0f} rad/s: vahvistus"
      f" {abs(jatkuva):.2f}, vaihe {math.degrees(cmath.phase(jatkuva)):.1f}°")
Tapa = Literal["euler", "backward_diff", "bilinear"]
SCIPY: dict[str, Tapa] = {"etenevä Euler": "euler",
                          "takeneva Euler": "backward_diff",
                          "Tustin": "bilinear"}
for h in (0.001, 0.005, 0.02):
    print(f"näyteväli {1e3 * h:.0f} ms")
    for tapa, nimi in SCIPY.items():
        b, a = diskretoi(h, tapa)
        bs, as_, _ = signal.cont2discrete(
            (np.array([K * TAU, K]), np.array([ALFA * TAU, 1.0])), h,
            method=nimi)
        assert np.allclose(np.ravel(bs), b) and np.allclose(as_, a)
        c = vaste(b, a, W_C, h)
        print(f"  {tapa:15} napa z = {-a[1]:6.3f}, vahvistus {abs(c):5.2f},"
              f" vaihe {math.degrees(cmath.phase(c)):5.1f}°")
