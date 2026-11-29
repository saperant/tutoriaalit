"""Kolme perusprosessia: viiveellinen, värähtelevä ja integroiva."""

import math

import numpy as np
from saatopiiri import Malli, Prosessi, Taulukko


def askelvaste(malli: Malli, kesto: float, dt: float) -> Taulukko:
    """Yksikköaskeleen vaste hetkillä dt, 2 dt, ..."""
    prosessi = Prosessi(malli, dt)
    return np.array([prosessi.askel(1.0) for _ in range(round(kesto / dt))])


# @alku fopdt
# Ensimmäinen kertaluku ja viive: K = 2, T = 10 s, L = 3 s.
K, T, L = 2.0, 10.0, 3.0
y = askelvaste(Malli((K,), (T, 1.0), viive=L), 60.0, 0.1)
print("ensimmäinen kertaluku ja viive")
for t in (2.0, L + T, L + 3 * T):
    tarkka = K * (1.0 - math.exp(-(t - L) / T)) if t > L else 0.0
    print(f"  t = {t:4.1f} s: y = {y[round(t / 0.1) - 1]:.4f}"
          f" (kaava {tarkka:.4f})")
# @loppu fopdt

# @alku toinen
# Toinen kertaluku: ominaistaajuus 2 rad/s, vaimennussuhde 0,3.
W0, ZETA = 2.0, 0.3
y = askelvaste(Malli((W0**2,), (1.0, 2 * ZETA * W0, W0**2)), 15.0, 0.01)
ylitys = 100.0 * (float(np.max(y)) - 1.0)
kaava = 100.0 * math.exp(-math.pi * ZETA / math.sqrt(1.0 - ZETA**2))
print("toinen kertaluku")
print(f"  ylitys {ylitys:.1f} % (kaava {kaava:.1f} %),"
      f" huippu hetkellä {0.01 * (int(np.argmax(y)) + 1):.2f} s")
# @loppu toinen

# @alku integroiva
# Integroiva prosessi: lähtö kasvaa niin kauan kuin ohjaus on päällä.
y = askelvaste(Malli((0.5,), (2.0, 1.0, 0.0)), 20.0, 0.1)
kulma = (y[-1] - y[-51]) / 5.0
print("integroiva prosessi")
print(f"  loppukulmakerroin {kulma:.3f} yksikköä/s, ei loppuarvoa")
# @loppu integroiva
