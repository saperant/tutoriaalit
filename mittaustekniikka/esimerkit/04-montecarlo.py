"""Sama budjetti Monte Carlolla: jakauman muoto tulee näkyviin."""

import math

import numpy as np
from epavarmuus import monte_carlo, yhdista
from uunimittaus import lukemat, malli, suureet

u = lukemat(20)
tulot = suureet(float(u.mean()), float(u.std(ddof=1)) / math.sqrt(len(u)))

# @alku vertailu
t, u_c, _ = yhdista(malli, tulot)
y = monte_carlo(malli, tulot, 400_000, siemen=3)
ala, yla = np.percentile(y, [2.5, 97.5])
print(f"kaava:       t = {t:.3f} °C, u_c = {u_c:.3f} °C,"
      f" 95 %: ±{2.0 * u_c:.2f} °C (k = 2)")
print(f"Monte Carlo: t = {y.mean():.3f} °C, u_c = {y.std():.3f} °C,"
      f" 95 %: -{t - ala:.2f} ... +{yla - t:.2f} °C")
print(f"todellinen kattavuuskerroin 95 %:lle: {(yla - ala) / 2 / u_c:.2f}")
sisalla = float(np.mean(np.abs(y - t) <= 2.0 * u_c))
print(f"välin ±2 u_c sisällä {100 * sisalla:.1f} % arvoista")
# @loppu vertailu
