"""Kun herkkyyskerroin pettää: amplitudi kahdesta komponentista.

Amplitudi A = sqrt(x^2 + y^2) lasketaan kahdesta kohinaisesta
komponentista. Kun signaali on kohinaa suurempi, kasautumislaki toimii.
Kun signaali on nolla, osittaisderivaatat ovat nollia ja kaava antaa
epävarmuudeksi nollan, vaikka tulos on aina positiivinen ja harhainen.
"""

from collections.abc import Sequence

import numpy as np
import numpy.typing as npt
from epavarmuus import Suure, monte_carlo, yhdista

Taulukko = npt.NDArray[np.float64]
SIGMA = 1.0     # komponentin kohinan keskihajonta, mV


# @alku amplitudi
def amplitudi(x: Sequence[Taulukko]) -> Taulukko:
    return np.asarray(np.sqrt(x[0]**2 + x[1]**2))


print(f"{'tosi A':>7}{'kaava A':>9}{'kaava u':>9}{'MC A':>8}{'MC u':>7}"
      f"{'harha':>7}")
for tosi in (10.0, 3.0, 1.0, 0.0):
    tulot = [Suure("x", tosi, SIGMA), Suure("y", 0.0, SIGMA)]
    a, u_a, _ = yhdista(amplitudi, tulot)
    y = monte_carlo(amplitudi, tulot, 400_000, siemen=5)
    print(f"{tosi:>7.1f}{a:>9.2f}{u_a:>9.2f}{y.mean():>8.2f}"
          f"{y.std():>7.2f}{y.mean() - tosi:>+7.2f}")
# @loppu amplitudi
